# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models

class TblAcontecimientos(models.Model):
    acont_id = models.AutoField(db_column='ACONT_ID', primary_key=True)  # Field name made lowercase.
    acont_fecha = models.DateField(db_column='ACONT_FECHA', blank=True, null=True)  # Field name made lowercase.
    acont_lugar = models.CharField(db_column='ACONT_LUGAR', max_length=50, blank=True, null=True)  # Field name made lowercase.
    acont_nombre = models.CharField(db_column='ACONT_NOMBRE', max_length=30, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tbl_acontecimientos'


class TblAuditoriaPagos(models.Model):
    audi_id = models.AutoField(db_column='AUDI_ID', primary_key=True)  # Field name made lowercase.
    audi_descripcion = models.CharField(db_column='AUDI_DESCRIPCION', max_length=200, blank=True, null=True)  # Field name made lowercase.
    audi_fecha = models.DateTimeField(db_column='AUDI_FECHA', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tbl_auditoria_pagos'


class TblPagos(models.Model):
    pago_id = models.AutoField(db_column='PAGO_ID', primary_key=True)  # Field name made lowercase.
    pago_fecha = models.DateField(db_column='PAGO_FECHA', blank=True, null=True)  # Field name made lowercase.
    pago_cantidad = models.IntegerField(db_column='PAGO_CANTIDAD', blank=True, null=True)  # Field name made lowercase.
    pers_fk = models.ForeignKey('TblPersonas', models.DO_NOTHING, db_column='PERS_FK', blank=True, null=True)  # Field name made lowercase.
    acon_fk = models.ForeignKey(TblAcontecimientos, models.DO_NOTHING, db_column='ACON_FK', blank=True, null=True)  # Field name made lowercase.

    def __str__(self):
        return f' Pago :{self.pago_id}, {self.pago_fecha}'
    
    class Meta:
        managed = False
        db_table = 'tbl_pagos'


class TblPersonas(models.Model):
    pers_id = models.AutoField(db_column='PERS_ID', primary_key=True)
    pers_nombre = models.CharField(db_column='PERS_NOMBRE', max_length=30, blank=True, null=True)  # Field name made lowercase.
    pers_correo = models.CharField(db_column='PERS_CORREO', max_length=30, blank=True, null=True)  # Field name made lowercase.
    pers_numero = models.CharField(db_column='PERS_NUMERO', max_length=30, blank=True, null=True)  # Field name made lowercase.

    def __str__(self):
        return self.pers_nombre
        
    class Meta:
        managed = False
        db_table = 'tbl_personas'
