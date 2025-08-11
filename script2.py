# -*- coding: utf-8 -*-

###Importar módulos
import arcpy
import arcpy.mapping as mapping
import os

mxd = arcpy.mapping.MapDocument("CURRENT")
df = arcpy.mapping.ListDataFrames(mxd)[0]


### Capa de recorte y folder de salida
clip_layer = r'D:\SIGS\Python_ArcMap\INSUMOS_VIDEO\shp\Santiago_Miahuatlan.shp'
output_folder = r'D:\SIGS\Python_ArcMap\INSUMOS_VIDEO\shp\shp_salida_script2'


### Recorre todas las capas visibles del MXD
for layer in arcpy.mapping.ListLayers(mxd, "", df):
    if layer.isFeatureLayer and layer.visible:
        try:
            print("Procesando capa " + layer.name)
            output_name = layer.name + "_clip.shp"
            output_path = os.path.join(output_folder, output_name)

            arcpy.Clip_analysis(in_features=layer,
                                clip_features=clip_layer,
                                out_feature_class=output_path)

            print("Guardado en: " + output_path)
        except Exception as e:
            print("❌ Error al procesar {}: {}".format(layer.name, e))

print("✅ Proceso completado.")

