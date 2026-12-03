from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.customer.rest.customer.serializers import CustomerSerializer
from services.order.models import Order
from services.order.rest.order.serializers import InvoiceSummarySerializer
from services.order.rest.order_form.serializers import OrderFormSerializerSimple
from services.task_tracer.models import TaskTracer


class TaskTracerSummarySerializer(BaseModelSerializer):
    assignee = serializers.PrimaryKeyRelatedField(read_only=True)
    approved_by = serializers.PrimaryKeyRelatedField(read_only=True)
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = TaskTracer
        fields = [
            "pk",
            "progress",
            "requirement",
            "time_sla",
            "assignee",
            "status",
            "due_date",
            "icc",
            "pattern_check",
            "color_check_started_at",
            "color_exported_at",
            "approved_by",
            "approval_file",
            "finishing_file",
            "resize_result_file",
            "layout_result_file",
            "export_result_file",
            "initial_design_file",
            "initial_design_notes",
            "sampling_notes",
            "error_notes",
            "created",
            "updated",
        ]


class TaskTracerOrderListSerializer(BaseModelSerializer):
    order_number = serializers.SerializerMethodField()
    customer = CustomerSerializer(read_only=True)
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)

    order_sequence = serializers.IntegerField(read_only=True)

    invoice = serializers.SerializerMethodField()
    order_form = serializers.SerializerMethodField()
    task_tracer = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            "pk",
            "order_number",
            "customer",
            "created_by",
            "order_sequence",
            "invoice",
            "order_form",
            "task_tracer",
        ]

    def get_order_number(self, obj):
        return getattr(obj, "identifier", None) or obj.order_number

    def get_task_tracer(self, obj):
        task_tracers = obj.task_tracers.all()
        task_tracer = next(iter(task_tracers), None)

        if task_tracer is None:
            return None

        return TaskTracerSummarySerializer(
            task_tracer,
            context=self.context,
        ).data

    def get_invoice(self, obj):
        for deposit in obj.deposits.all():
            for invoice in deposit.invoice.all():
                if not invoice.is_deposit_invoice:
                    return InvoiceSummarySerializer(
                        invoice,
                        context=self.context,
                    ).data

        return None

    def get_order_form(self, obj):
        order_forms = obj.order_forms.all()
        order_form = next(iter(order_forms), None)

        if order_form is None:
            return None

        return OrderFormSerializerSimple(
            order_form,
            context=self.context,
        ).data