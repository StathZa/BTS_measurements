# Contains all relevant SQL queries
from utils.dependencies import os, mp, datetime

yr = datetime.now().year

nisa_dslam_full_query = f"""
    SELECT 
        period_start_time, siteid, consumed_energy_kwh, gsm_lte_consumed_energy_kwh, nr_consumed_energy_kwh,
                  gsm_lte_bb_consumed_energy_kwh, nr_bb_consumed_energy_kwh,
                  gsm_lte_ru_consumed_energy_kwh, nr_ru_consumed_energy_kwh,
                  gsm_lte_bb_00_08_consumed_energy_kwh, nr_bb_00_08_consumed_energy_kwh,
                  gsm_lte_ru_00_08_consumed_energy_kwh, nr_ru_00_08_consumed_energy_kwh,
                  nr_ru_08_16_consumed_energy_kwh, nr_bb_16_00_consumed_energy_kwh,
                  gsm_lte_bb_08_16_consumed_energy_kwh, nr_bb_08_16_consumed_energy_kwh,
                  gsm_lte_ru_08_16_consumed_energy_kwh, gsm_lte_bb_16_00_consumed_energy_kwh ,
                  gsm_lte_ru_16_00_consumed_energy_kwh, nr_ru_16_00_consumed_energy_kwh, par_dt
    FROM
        energy_efficiency.mobile_consumption_day
--        WHERE MOD(HASH(period_start_time, siteid, consumed_energy_kwh, gsm_lte_consumed_energy_kwh, mobile_consumption_day.nr_consumed_energy_kwh, gsm_lte_bb_consumed_energy_kwh, nr_bb_consumed_energy_kwh, gsm_lte_ru_consumed_energy_kwh), {min(25, mp.cpu_count())}) = WORKER
"""

diff_dt_query = """
    SELECT 
        b.start_date, b.end_date, DATEDIFF('day', b.start_date, b.end_date) AS diff_date
    FROM (
         SELECT (a.min_period_start_time - INTERVAL '24 MONTHS' + INTERVAL '1 DAY') AS start_date,
                 a.max_period_start_time AS end_date
                 FROM (
              SELECT MIN(period_start_time) AS min_period_start_time,
                     MAX(period_start_time) AS max_period_start_time
              FROM energy_efficiency.mobile_consumption_day
         WHERE par_dt >='20230101') a) b
"""

weather_query = """
    SELECT 
        weather.loc_id, weather.weatherid, weather.main_temp,  weather.main_humidity, 
        weather.wind_speed, weather.par_dt  
    FROM ( 
          SELECT 
            cast(c.loc_id as int) AS loc_id, cast(MAX(c.weatherid) AS int) AS weatherid, 
            MAX(main_temp) AS main_temp, MAX(main_humidity) AS main_humidity, MAX(wind_speed) AS wind_speed, c.par_dt  
          FROM (
                SELECT
                    a.par_dt,b.loc_id, b.weatherid, ROUND(AVG(a.main_temp), 2) AS main_temp, 
                    ROUND(AVG(a.main_humidity), 2) AS main_humidity, ROUND(AVG(a.wind_speed), 2) AS wind_speed
                FROM  
                    open_weather_map.openweathermap_final a, 
                    open_weather_map.nearest_station_mobile b 
                WHERE a.id=b.weatherid AND a.weather_type = 'current' AND par_dt >='20230101'
                GROUP BY a.par_dt,b.loc_id, b.weatherid ) c
          GROUP BY c.loc_id, c.par_dt )  weather
"""

mobile_tech_query = f"""
    SELECT * 
    FROM (
          SELECT 
              par_dt as data_par_dt,coalesce(siteid,  0) as data_siteid, 
              coalesce(ul_traffic_2g, 0) as ul_traffic_2g, coalesce(dl_traffic_2g, 0) as dl_traffic_2g, 
              coalesce(ul_traffic_4g, 0) as ul_traffic_4g , coalesce(dl_traffic_4g, 0) as dl_traffic_4g, 
              coalesce(ul_traffic_5g, 0) as ul_traffic_5g , coalesce(dl_traffic_5g, 0) as  dl_traffic_5g
          FROM energy_efficiency.mobile_technology_data
--          WHERE MOD(HASH(par_dt, siteid, ul_traffic_2g,dl_traffic_2g,ul_traffic_4g,dl_traffic_4g,ul_traffic_5g,dl_traffic_5g), {min(25, mp.cpu_count())}) = WORKER
          ) m
"""

coords_query = """SELECT siteid, longitude, latitude FROM energy_efficiency.mobile_coord"""

bills_query = f"""
    SELECT 
        siteid,onomasia,paroxi,paroxos,new_bill_code,mv_lv,bill_type,last_date,previous_date,daily_consumption
    FROM energy_efficiency.plpl2
    WHERE category = 'Cosmote BTS' AND (bill_type='Εκκαθαριστικός' or bill_type='Τελικός')
--    AND MOD(HASH(paroxi), {min(25, mp.cpu_count())}) = WORKER
"""

mltm_query = "SELECT * FROM energy_efficiency.mltm_bts"

features_query = f"""
    SELECT 
        siteid, par_dt, feature_2G_BCCH, feature_2G_BCCH_00_08, feature_2G_BCCH_08_16, 
        feature_2G_BCCH_16_00, feature_2G_MicroTXSleep, feature_2G_MicroTXSleep_00_08, 
        feature_2G_MicroTXSleep_08_16, feature_2G_MicroTXSleep_16_00, feature_4G_MicroTXSleep, 
        feature_4G_MicroTXSleep_00_08, feature_4G_MicroTXSleep_08_16, feature_4G_MicroTXSleep_16_00, 
        feature_4G_CellSleepMode, feature_4G_CellSleepMode_00_08, feature_4G_CellSleepMode_08_16, 
        feature_4G_CellSleepMode_16_00, feature_2G, feature_2G_00_08, feature_2G_08_16, 
        feature_2G_16_00, feature_4G, feature_4G_00_08, feature_4G_08_16, feature_4G_16_00, feature_4G_2G
    FROM energy_efficiency.features_per_site_bts
    WHERE MOD(HASH(siteid), {min(25, mp.cpu_count())}) = WORKER
"""