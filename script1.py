# -*- coding: utf-8 -*-


###Importar módulos###
import arcpy
import arcpy.mapping as mapping
import os

mxd = mapping.MapDocument("CURRENT")

### Define la ruta al espacio de trabajo
arcpy.env.workspace = "D:\SIGS\Python_ArcMap\INSUMOS_VIDEO\shp"

# Define la capa de recorte 
capa_recorte = "Santiago_Miahuatlan.shp"  

### Define la lista de capas que quieres recortar
layers = ["via_ferrea50_I", "calle50_I", "carretera50_I", "corriente_ag50_I", 
            "curva_nivel50_I", "area_cultiv50_a", "localidad50_a"]


### Define la carpeta de salida
carpeta_salida = "D:\SIGS\Python_ArcMap\INSUMOS_VIDEO\shp\shp_salida_script1"

### Itera sobre cada capa y la recorta
for capa in layers:
    output_name = capa + "_clip.shp"
    salida = os.path.join(carpeta_salida, output_name)

    ###Ejecuta la herramienta clip dentro de un try-except
    try:
        print("Recortando... " + capa)
        arcpy.Clip_analysis(capa, capa_recorte, salida)
        print("Recorte exitoso para " + capa)
    except arcpy.ExecuteError:
        print(arcpy.GetMessages(2))
    except Exception as e:
        print(e.args[0])

print("Proceso de recorte completado.")
