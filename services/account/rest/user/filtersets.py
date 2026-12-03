import django_filters

from services.account.models import User


class UserFilterSet(django_filters.FilterSet):
    roles = django_filters.CharFilter(method="filter_roles")
    is_designer = django_filters.BooleanFilter(method="filter_is_designer")

    def filter_roles(self, queryset, name, value):
        role_ids = value.split(",")
        return queryset.filter(roles__subid__in=role_ids).distinct()

    def filter_is_designer(self, queryset, name, value):
        return queryset.filter(roles__is_designer=value).distinct()

    class Meta:
        model = User
        fields = ["roles", "is_designer"]