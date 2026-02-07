import requests as r
import json
from databricks.connect import DatabricksSession

spark = DatabricksSession.builder.getOrCreate()

sess = r.Session()
stations =['KRDU', 'KAGC', 'KMKE', 'KDCA']
for stationId in stations:
    api_params = {
        "require_qc": "false"
    }
    resp = sess.get(
        url = rf'https://api.weather.gov//stations/{stationId}/observations/latest',
        params=api_params
    )

    weather_observations = resp.json()

    columns = [
        "observation_time",
        "station",
        "temperature",
    ]

    latest_observation = [(
        weather_observations['properties']['timestamp'],
        weather_observations['properties']['stationName'],
        weather_observations['properties']['temperature']['value'],
    )]

    weatherObservations = spark.createDataFrame(latest_observation).toDF(*columns)

    weatherObservations.write.saveAsTable(
        name = 'staging.weather.observations',
        mode = 'append'
    )