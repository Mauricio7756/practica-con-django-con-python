from decimal import Decimal

from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.core import mail
from django.test import TestCase
from django.test import override_settings
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from django.urls import reverse

from empleados_mike.models import Cliente, Departamento, DetalleVenta, Empleado, Producto, Venta


class AuthFlowTests(TestCase):
    def setUp(self):
        self.username = "tester"
        self.password = "ClaveSegura123"
        self.user = User.objects.create_user(
            username=self.username,
            email="tester@example.com",
            password=self.password,
        )

    def test_login_page_loads(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)

    def test_login_success_redirects_home(self):
        response = self.client.post(
            reverse("login"),
            {"username": self.username, "password": self.password},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["user"].is_authenticated)
        self.assertRedirects(response, reverse("home"))

    def test_home_requires_authentication(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_set_language_persists_cookie(self):
        response = self.client.post(
            reverse("set_language"),
            {"language": "en", "next": reverse("login")},
            follow=False,
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse("login"))
        self.assertEqual(response.cookies["django_language"].value, "en")

    def test_login_uses_english_when_language_cookie_is_en(self):
        self.client.cookies["django_language"] = "en"

        response = self.client.get(reverse("login"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Access Control System")
        self.assertContains(response, "Username")
        self.assertContains(response, "Don't have an account?")

    def test_register_uses_english_when_language_cookie_is_en(self):
        self.client.cookies["django_language"] = "en"

        response = self.client.get(reverse("registro"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "New User Registration")
        self.assertContains(response, "Already have an account?")

    def test_home_shows_tools_card_for_staff(self):
        staff_user = User.objects.create_user(
            username="staff_home",
            email="staff_home@example.com",
            password="ClaveSegura123!",
            is_staff=True,
        )
        self.client.force_login(staff_user)

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse("test_email"))

    def test_home_uses_english_when_language_cookie_is_en(self):
        self.client.force_login(self.user)
        self.client.cookies["django_language"] = "en"

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Welcome")
        self.assertContains(response, "Total transactions")
        self.assertContains(response, "Inventory Control")


class ProductoCrudTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="admin", password="ClaveSegura123", is_staff=True)
        self.client.force_login(self.user)

    def test_create_producto(self):
        response = self.client.post(
            reverse("crear_producto"),
            {
                "nombre": "Ryzen 5 7600",
                "marca": "AMD",
                "precio": "249.99",
                "stock": 10,
                "categoria": "CPU",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("listar_productos"))
        self.assertTrue(Producto.objects.filter(nombre="Ryzen 5 7600").exists())

    def test_update_producto(self):
        producto = Producto.objects.create(
            nombre="RTX 4060",
            marca="NVIDIA",
            precio=Decimal("399.99"),
            stock=4,
            categoria="GPU",
        )

        response = self.client.post(
            reverse("editar_producto", args=[producto.pk]),
            {
                "nombre": "RTX 4060 Ti",
                "marca": "NVIDIA",
                "precio": "449.99",
                "stock": 6,
                "categoria": "GPU",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("listar_productos"))
        producto.refresh_from_db()
        self.assertEqual(producto.nombre, "RTX 4060 Ti")
        self.assertEqual(producto.stock, 6)

    def test_delete_producto(self):
        producto = Producto.objects.create(
            nombre="Kingston Fury 32GB",
            marca="Kingston",
            precio=Decimal("129.99"),
            stock=7,
            categoria="RAM",
        )

        response = self.client.post(
            reverse("eliminar_producto", args=[producto.pk]),
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("listar_productos"))
        self.assertFalse(Producto.objects.filter(pk=producto.pk).exists())

    def test_list_producto_displays_items(self):
        Producto.objects.create(
            nombre="WD Blue 1TB",
            marca="Western Digital",
            precio=Decimal("59.99"),
            stock=12,
            categoria="STO",
        )

        response = self.client.get(reverse("listar_productos"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "WD Blue 1TB")

    def test_list_producto_shows_staff_email_tool_shortcut(self):
        response = self.client.get(reverse("listar_productos"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse("test_email"))


class DepartamentoCrudTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="gestion", password="ClaveSegura123")
        self.client.force_login(self.user)

    def test_create_departamento(self):
        response = self.client.post(
            reverse("crear_departamento"),
            {
                "nombre": "Soporte",
                "descripcion": "Área de soporte técnico",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("home"))
        self.assertTrue(Departamento.objects.filter(nombre="Soporte").exists())


class EmpleadoCrudTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="rrhh", password="ClaveSegura123")
        self.colaborador = User.objects.create_user(username="colaborador", password="ClaveSegura123")
        self.departamento = Departamento.objects.create(nombre="Ventas", descripcion="Área comercial")
        self.client.force_login(self.user)

    def test_create_empleado(self):
        response = self.client.post(
            reverse("crear_empleado"),
            {
                "user": self.colaborador.pk,
                "puesto": "Asesor",
                "departamento": self.departamento.pk,
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("listar_empleados"))
        self.assertTrue(
            Empleado.objects.filter(user=self.colaborador, puesto="Asesor", departamento=self.departamento).exists()
        )

    def test_update_empleado(self):
        empleado = Empleado.objects.create(
            user=self.colaborador,
            puesto="Asesor",
            departamento=self.departamento,
        )

        response = self.client.post(
            reverse("editar_empleado", args=[empleado.pk]),
            {
                "user": self.colaborador.pk,
                "puesto": "Supervisor",
                "departamento": self.departamento.pk,
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("listar_empleados"))
        empleado.refresh_from_db()
        self.assertEqual(empleado.puesto, "Supervisor")

    def test_delete_empleado(self):
        empleado = Empleado.objects.create(
            user=self.colaborador,
            puesto="Asesor",
            departamento=self.departamento,
        )

        response = self.client.post(
            reverse("eliminar_empleado", args=[empleado.pk]),
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("listar_empleados"))
        self.assertFalse(Empleado.objects.filter(pk=empleado.pk).exists())


class VentaViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="ventas", password="ClaveSegura123", is_staff=True)
        self.client.force_login(self.user)

        self.cliente = Cliente.objects.create(nombre="Cliente Demo", telefono="555123")
        self.producto = Producto.objects.create(
            nombre="SSD NVMe 1TB",
            marca="Samsung",
            precio=Decimal("89.99"),
            stock=15,
            categoria="STO",
        )
        self.venta = Venta.objects.create(cliente=self.cliente, total=Decimal("179.98"))
        DetalleVenta.objects.create(venta=self.venta, producto=self.producto, cantidad=2)

    def test_list_ventas_shows_stats(self):
        response = self.client.get(reverse("listar_ventas"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total_ingresos"], Decimal("179.98"))
        self.assertEqual(response.context["promedio_venta"], Decimal("179.980000000000"))
        self.assertContains(response, "Cliente Demo")

    def test_detalle_venta_loads(self):
        response = self.client.get(reverse("detalle_venta", args=[self.venta.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "SSD NVMe 1TB")

    def test_venta_views_require_login(self):
        self.client.logout()

        list_response = self.client.get(reverse("listar_ventas"))
        detail_response = self.client.get(reverse("detalle_venta", args=[self.venta.pk]))

        self.assertEqual(list_response.status_code, 302)
        self.assertIn(reverse("login"), list_response.url)
        self.assertEqual(detail_response.status_code, 302)
        self.assertIn(reverse("login"), detail_response.url)

    def test_list_ventas_shows_staff_email_tool_shortcut(self):
        response = self.client.get(reverse("listar_ventas"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse("test_email"))


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class UserRegistrationAndPasswordResetTests(TestCase):
    def test_user_registration_creates_account_and_logs_in(self):
        response = self.client.post(
            reverse("registro"),
            {
                "username": "nuevo_usuario",
                "email": "nuevo_usuario@example.com",
                "password1": "ClaveSegura123!",
                "password2": "ClaveSegura123!",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("home"))
        self.assertTrue(User.objects.filter(username="nuevo_usuario").exists())
        self.assertTrue(User.objects.filter(email="nuevo_usuario@example.com").exists())
        self.assertTrue(response.context["user"].is_authenticated)

    def test_password_reset_request_sends_email_for_existing_user(self):
        user = User.objects.create_user(
            username="reset_user",
            email="reset@example.com",
            password="ClaveSegura123!",
        )

        response = self.client.post(
            reverse("password_reset"),
            {"email": user.email},
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn(user.email, mail.outbox[0].to)
        self.assertIn("password-reset-confirm", mail.outbox[0].body)

    def test_password_reset_done_page_loads(self):
        response = self.client.get(reverse("password_reset_done"))
        self.assertEqual(response.status_code, 200)

    def test_password_reset_request_page_uses_english_when_language_cookie_is_en(self):
        self.client.cookies["django_language"] = "en"

        response = self.client.get(reverse("password_reset"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Recover")
        self.assertContains(response, "Send Instructions")
        self.assertContains(response, "Back to sign in")

    def test_password_reset_confirm_changes_password_and_allows_login(self):
        user = User.objects.create_user(
            username="reset_confirm_user",
            email="reset_confirm@example.com",
            password="PasswordViejo123!",
        )

        uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)

        confirm_response = self.client.get(
            reverse("password_reset_confirm", args=[uidb64, token]),
            follow=True,
        )
        self.assertEqual(confirm_response.status_code, 200)

        new_password = "PasswordNuevo123!"
        post_response = self.client.post(
            confirm_response.request["PATH_INFO"],
            {
                "new_password1": new_password,
                "new_password2": new_password,
            },
            follow=True,
        )

        self.assertEqual(post_response.status_code, 200)
        self.assertRedirects(post_response, reverse("password_reset_complete"))

        user.refresh_from_db()
        self.assertTrue(user.check_password(new_password))

        login_response = self.client.post(
            reverse("login"),
            {"username": user.username, "password": new_password},
            follow=True,
        )
        self.assertEqual(login_response.status_code, 200)
        self.assertTrue(login_response.context["user"].is_authenticated)


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class TestEmailToolTests(TestCase):
    def setUp(self):
        self.staff_user = User.objects.create_user(
            username="staff",
            email="staff@example.com",
            password="ClaveSegura123!",
            is_staff=True,
        )
        self.normal_user = User.objects.create_user(
            username="normal",
            email="normal@example.com",
            password="ClaveSegura123!",
            is_staff=False,
        )

    def test_test_email_requires_login(self):
        response = self.client.get(reverse("test_email"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_test_email_blocks_non_staff(self):
        self.client.force_login(self.normal_user)
        response = self.client.get(reverse("test_email"), follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("home"))

    def test_test_email_sends_message_for_staff(self):
        self.client.force_login(self.staff_user)
        response = self.client.post(
            reverse("test_email"),
            {
                "destinatario": "destino@example.com",
                "asunto": "Prueba SMTP",
                "mensaje": "Correo de prueba desde herramienta web.",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("test_email"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].subject, "Prueba SMTP")
        self.assertIn("destino@example.com", mail.outbox[0].to)
