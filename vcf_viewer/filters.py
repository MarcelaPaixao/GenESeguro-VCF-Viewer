from django import forms
import django_filters
from .models import *
from django.db.models import Q

class VarianteFilter(django_filters.FilterSet):
    def filter_not_null(self, queryset, name, value):
        # Só aplica o filtro se a caixa estiver marcada (value == True)
        if value:
            lookup = '__'.join([name, 'isnull'])
            return queryset.filter(**{lookup:False})
        return queryset
    
    # Método específico para filtrar coluna "Filtro", em que o NULL na verdade pode ser "PASS"
    def filter_not_pass(self, queryset, name, value):
        if value:
            lookup_null_word = '__'.join([name, 'exact'])
            lookup = '__'.join([name, 'isnull'])
            return queryset.exclude(
                Q(**{lookup:True}) |  Q(**{lookup_null_word: "PASS"})
            )
        return queryset
    
    def filter_exact_toggle(self, queryset, name, value):
        if value:
            search_term = self.data.get(name)
            if search_term:
                lookup = '__'.join([name, 'exact'])
                return queryset.filter(**{lookup:search_term})
        return queryset

    def filter_for_size(self, queryset, name, value):
        if value.isdigit():
            lookup = '__'.join([name, 'regex'])
            return  queryset.filter(**{lookup: r'(^|,)[^,]{' + str(value) + r'}(,|$)'})

        elif value.endswith('+') and value[:-1].isdigit():
            lookup = '__'.join([name, 'regex'])
            return queryset.filter(**{lookup: r'(^|,)[^,]{' + str(value[:-1]) + r',}(,|$)'})

        elif value.endswith('-') and value[:-1].isdigit():
            lookup = '__'.join([name, 'regex'])
            return queryset.filter(**{f"{name}__regex": r'(^|,)[^,]{1,' + str(value[:-1]) + r'}(,|$)'})

        elif self.data.get(f"{name}__exact"):
            return queryset

        else:
            lookup = '__'.join([name, 'icontains'])
            return queryset.filter(**{lookup:value})


    id_variante__gte = django_filters.NumberFilter(
        field_name='id_variante', 
        lookup_expr='gte'
    ) 
    id_variante__lte = django_filters.NumberFilter(
        field_name='id_variante', 
        lookup_expr='lte'
    ) 
    id_variante__notnull = django_filters.BooleanFilter(
        field_name='id_variante', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    id_variante__exact = django_filters.BooleanFilter(
        field_name='id_variante', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    chrom__notnull = django_filters.BooleanFilter(
        field_name='chrom', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    
    chrom__exact = django_filters.BooleanFilter(
        field_name='chrom', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    pos__gte = django_filters.NumberFilter(
        field_name='pos', 
        lookup_expr='gte'
    ) 
    pos__lte = django_filters.NumberFilter(
        field_name='pos', 
        lookup_expr='lte'
    ) 
    pos__notnull = django_filters.BooleanFilter(
        field_name='pos', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    pos__exact = django_filters.BooleanFilter(
        field_name='pos', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    
    ref = django_filters.CharFilter(
        field_name='ref', 
        method='filter_for_size', 
    )
    ref__notnull = django_filters.BooleanFilter(
        field_name='ref', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    
    ref__exact = django_filters.BooleanFilter(
        field_name='ref', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )


    alt = django_filters.CharFilter(
        field_name='alt', 
        method='filter_for_size', 
    )
    alt__notnull = django_filters.BooleanFilter(
        field_name='alt', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    
    alt__exact = django_filters.BooleanFilter(
        field_name='alt', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    qual__gte = django_filters.NumberFilter(
        field_name='qual', 
        lookup_expr='gte'
    ) 
    qual__lte = django_filters.NumberFilter(
            field_name='qual', 
            lookup_expr='lte'
    ) 
    qual__notnull = django_filters.BooleanFilter(
        field_name='qual', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    qual__exact = django_filters.BooleanFilter(
        field_name='qual', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    filter__notnull = django_filters.BooleanFilter(
        field_name='filter', 
        method='filter_not_pass',
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    
    filter__exact = django_filters.BooleanFilter(
        field_name='filter', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    # info_dp__gte = django_filters.NumberFilter(
    #     field_name='info_dp', 
    #     lookup_expr='gte'
    # ) 
    # info_dp__lte = django_filters.NumberFilter(
    #     field_name='info_dp', 
    #     lookup_expr='lte'
    # ) 
    info_dp__notnull = django_filters.BooleanFilter(
        field_name='info_dp', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    info_dp__exact = django_filters.BooleanFilter(
        field_name='info_dp', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    info_gt__notnull = django_filters.BooleanFilter(
        field_name='info_gt', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    
    info_gt__exact = django_filters.BooleanFilter(
        field_name='info_gt', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )


    class Meta:
        model = FilteredVariantes
        fields =  ['id_variante', 'chrom', 'pos', 'ref', 'alt', 'qual', 'filter', 'info_dp', 'info_gt']

        filter_overrides = {
            models.TextField: {
                'filter_class': django_filters.CharFilter,
                'extra': lambda f: {
                    'lookup_expr' : 'icontains',
                },
            },
            models.IntegerField: {
                'filter_class': django_filters.NumberFilter,
                'extra': lambda f: {
                    'lookup_expr' : 'icontains',
                },
            },
            models.FloatField: {
                'filter_class': django_filters.NumberFilter,
                'extra': lambda f: {
                    'lookup_expr' : 'icontains',
                },
            },
            models.DecimalField: {
                'filter_class': django_filters.NumberFilter,
                'extra': lambda f: {
                    'lookup_expr' : 'icontains',
                },
            },
        }

class AmostraFilter(django_filters.FilterSet):
    
    def filter_not_null(self, queryset, name, value):
        # Só aplica o filtro se a caixa estiver marcada (value == True)
        if value:
            lookup = '__'.join([name, 'isnull'])
            return queryset.filter(**{lookup:False})
        return queryset
    
    def filter_exact_toggle(self, queryset, name, value):
        if value:
            search_term = self.data.get(name)
            if search_term:
                lookup = '__'.join([name, 'exact'])
                return queryset.filter(**{lookup:search_term})
        return queryset

    id_variante__gte = django_filters.NumberFilter(
        field_name='id_variante', 
        lookup_expr='gte'
    ) 
    id_variante__lte = django_filters.NumberFilter(
        field_name='id_variante',
        lookup_expr='lte'
    ) 
    id_variante = django_filters.NumberFilter(
        field_name='id_variante__id_variante',
        lookup_expr='icontains'
    )

    id_variante__notnull = django_filters.BooleanFilter(
        field_name='id_variante', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    id_variante__exact = django_filters.BooleanFilter(
        field_name='id_variante', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    amostra__notnull = django_filters.BooleanFilter(
        field_name='amostra', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    
    amostra__exact = django_filters.BooleanFilter(
        field_name='amostra', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    gt__notnull = django_filters.BooleanFilter(
        field_name='gt', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    gt__exact = django_filters.BooleanFilter(
        field_name='gt', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    af__gte = django_filters.NumberFilter(
        field_name='af', 
        lookup_expr='gte'
    ) 
    af__lte = django_filters.NumberFilter(
            field_name='af', 
            lookup_expr='lte'
    ) 
    af__notnull = django_filters.BooleanFilter(
        field_name='af', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    af__exact = django_filters.BooleanFilter(
        field_name='af', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )

    dp__gte = django_filters.NumberFilter(
        field_name='dp', 
        lookup_expr='gte'
    ) 
    dp__lte = django_filters.NumberFilter(
        field_name='dp', 
        lookup_expr='lte'
    ) 
    dp__notnull = django_filters.BooleanFilter(
        field_name='dp', 
        method='filter_not_null', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )
    dp__exact = django_filters.BooleanFilter(
        field_name='dp', 
        method='filter_exact_toggle', 
        widget=forms.CheckboxInput(attrs={'class': 'hidden-checkbox'})
    )


    class Meta:
        model = FilteredAmostras
        fields =  ['id_variante', 'amostra', 'gt', 'af', 'dp']

        filter_overrides = {
            models.TextField: {
                'filter_class': django_filters.CharFilter,
                'extra': lambda f: {
                    'lookup_expr' : 'icontains',
                },
            },
            models.IntegerField: {
                'filter_class': django_filters.NumberFilter,
                'extra': lambda f: {
                    'lookup_expr' : 'icontains',
                },
            },
            models.FloatField: {
                'filter_class': django_filters.NumberFilter,
                'extra': lambda f: {
                    'lookup_expr' : 'icontains',
                },
            },
        }