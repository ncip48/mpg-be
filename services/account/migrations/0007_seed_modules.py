from django.db import migrations

# Kode harus sama dengan `required_module_code` di view backend
# dan MODULES_DICTIONARY di frontend (src/data/internal/modules.ts).
MODULES = [
    ("dashboard", "Dashboard"),
    ("user", "User"),
    ("role", "Role"),
    ("pesanan", "Pesanan"),
    ("pre-produksi", "Pre Produksi"),
    ("forecasting", "Forecasting"),
    ("verifikasi-qc-press", "Verifikasi QC Press"),
    ("verifikasi-print", "Verifikasi Print"),
    ("verifikasi-qc-line", "Verifikasi QC Line"),
    ("verifikasi-qc-potong", "Verifikasi QC Potong"),
    ("verifikasi-qc-finishing", "Verifikasi QC Finishing"),
    ("pembagian-penjahit", "Pembagian Penjahit"),
    ("komplain", "Komplain"),
    ("reject", "Reject"),
    ("task-tracer", "Task Tracer"),
    ("penerimaan-warehouse", "Penerimaan Warehouse"),
    ("pengiriman-warehouse", "Pengiriman Warehouse"),
    ("raw-material-bahan-baku", "Raw Material (Bahan Baku)"),
    ("raw-material-purchase-order", "Raw Material Purchase Order"),
    ("raw-material-supplier", "Raw Material Supplier"),
    ("master-produk", "Master Produk"),
    ("varian-produk", "Varian Produk"),
    ("toko", "Toko"),
    ("kustomer", "Kustomer"),
    ("kain", "Kain"),
    ("printer", "Printer"),
    ("penjahit", "Penjahit"),
]


def seed_modules(apps, schema_editor):
    Module = apps.get_model("account", "Module")
    for code, description in MODULES:
        Module.objects.get_or_create(
            code=code,
            defaults={"description": description, "is_active": True},
        )


def unseed_modules(apps, schema_editor):
    Module = apps.get_model("account", "Module")
    Module.objects.filter(code__in=[code for code, _ in MODULES]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("account", "0006_role_is_designer"),
    ]

    operations = [
        migrations.RunPython(seed_modules, unseed_modules),
    ]
