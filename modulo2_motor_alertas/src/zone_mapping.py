# Importaciones
import pandas as pd
from modulo2_motor_alertas.config.paths import DATASET_PATH
from shapely import wkt

def polygon_wkt_transformation_to_coordinates() -> dict:
    """
    Función que aplica transformaciones a los poligonos geográficos
    de cada zona para encontrar sus coordenadas.
    
    Return: 
        - coordinates_zone = {
            "zona_1": { "longitude": val1, "latitude": val2 },
            "zona_2": { "longitude": val1, "latitude": val2 },
        }
    """
    # Cargando dataset de zonas
    df_zone_info     = pd.read_excel(DATASET_PATH, sheet_name=1)
    df_zone_polygons = pd.read_excel(DATASET_PATH, sheet_name=2)
    
    # Transformando cada poligono en una geometría
    def parse_geometry(value):
        try:
            return wkt.loads(value)
        except Exception:
            return None
    
    df_zone_polygons["geometry"] = df_zone_polygons["GEOMETRY_WKT"].apply(parse_geometry)
    
    # Obtener un punto dentro de cada polígono de la zona
    df_zone_polygons["point"] = df_zone_polygons["geometry"].apply(
        lambda polygon: (
            polygon.representative_point()
            if polygon is not None and not polygon.is_empty
            else None
        )
    )

    # Extraer las coordenadas para cada zona
    df_zone_polygons["longitude"] = df_zone_polygons["point"].apply(
        lambda point: point.x if point is not None else None
    )

    df_zone_polygons["latitude"] = df_zone_polygons["point"].apply(
        lambda point: point.y if point is not None else None
    )
    
    # Rellenando las zonas que presentaron problemas
    zone_coordinates = df_zone_info.set_index("ZONE")[["LONGITUDE_CENTER", "LATITUDE_CENTER"]].to_dict("index")

    for idx, row in df_zone_polygons.iterrows():
        
        if pd.isna(row["longitude"]) or pd.isna(row["latitude"]):
            zone_name = row["ZONE_NAME"]

            if zone_name in zone_coordinates:
                df_zone_polygons.loc[idx, "longitude"] = zone_coordinates[zone_name]["LONGITUDE_CENTER"]
                df_zone_polygons.loc[idx, "latitude"]  = zone_coordinates[zone_name]["LATITUDE_CENTER"]
                
    return df_zone_polygons.set_index("ZONE_NAME")[["longitude", "latitude"]].to_dict("index")