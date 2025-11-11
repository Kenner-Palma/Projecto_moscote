from django.contrib import admin
from myapps.eventos.models import TblPersonas, TblAcontecimientos, TblPagos, TblAuditoriaPagos

class PersonaAdmin(admin.ModelAdmin):
    list_display = ('pers_nombre', 'pers_correo', 'pers_numero')
    list_filter = ('pers_nombre',)
    search_fields = ('pers_nombre', 'pers_correo', 'pers_numero')
    ordering = ('pers_nombre', 'pers_correo')

    fieldsets = (
        ('Información Personal', {
            'fields': ('pers_nombre', 'pers_correo', 'pers_numero')
        }),
    )
    
    # Admin para la tabla TblAcontecimientos
class AcontecimientoAdmin(admin.ModelAdmin):
    list_display = ('acont_nombre', 'acont_fecha', 'acont_lugar')
    list_filter = ('acont_fecha', 'acont_lugar')
    search_fields = ('acont_nombre', 'acont_lugar')
    ordering = ('acont_fecha',)

# Admin para la tabla TblPagos
class PagoAdmin(admin.ModelAdmin):
    list_display = ('pago_id', 'pago_fecha', 'pago_cantidad', 'pers_fk', 'acon_fk')
    list_filter = ('pago_fecha', 'pers_fk', 'acon_fk')
    search_fields = ('pago_id', 'pers_fk__pers_nombre', 'acon_fk__acont_nombre')
    raw_id_fields = ('pers_fk', 'acon_fk')
    ordering = ('-pago_fecha',)

# Admin para la tabla TblAuditoriaPagos
class AuditoriaPagoAdmin(admin.ModelAdmin):
    list_display = ('audi_id', 'audi_descripcion', 'audi_fecha')
    list_filter = ('audi_fecha',)
    search_fields = ('audi_descripcion',)
    ordering = ('-audi_fecha',)

admin.site.register(TblPersonas, PersonaAdmin)
admin.site.register(TblAcontecimientos, AcontecimientoAdmin)
admin.site.register(TblPagos, PagoAdmin)
admin.site.register(TblAuditoriaPagos, AuditoriaPagoAdmin)
