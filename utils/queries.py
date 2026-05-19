# Contains all relevant SQL queries
from utils.dependencies import os, mp, datetime

yr = datetime.now().year

rmu_query = f"""
    SELECT
        max(par_dt) as par_dt_rmu 
    FROM energy_efficiency.rmu3;
"""

archive_metadata_query = f"""
    SELECT
        DISTINCT(b.par_dt)
    FROM aums.archive_metadata b 
    WHERE b.par_dt>='{yr}0101'
"""

xdb_nisa_dslam_query = f"""
    SELECT 
        DISTINCT(b.par_Dt) AS par_dt2 
    FROM energy_efficiency.extremedb_nisa_dslam_port_statistics b 
    WHERE b.par_dt>='{yr}0101'
"""

nisa_dslam_full_query = f"""
    SELECT
        *
    FROM  energy_efficiency.extremedb_nisa_dslam_port_statistics
    WHERE
        par_dt = 'XXXXXXX'
--        AND MOD(HASH(paketo_a, paketo_b, paketo_c, paketo_d, paketo_e, paketo_f, paketo_k, paketo_l), {min(25, mp.cpu_count())}) = 
"""

aums_query = f"""
    SELECT
        b.eett, b.site, b.device, b.asset_type, b.parameter,
        PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY a.value)
            OVER (PARTITION BY b.eett, b.site, b.device, b.asset_type, b.parameter) AS value
    FROM
        aums.archive_data a
    JOIN
        aums.archive_metadata b
    ON
        a.parameter_id = b.parameter_id
        AND a.par_dt = b.par_dt
    WHERE
        b.parameter IN (
            'Ρεύμα ανορθωτή', 'Συνολικό ρεύμα ανορθωτών', 'Ένταση ρεύματος φορτίου', 'Ένταση εξόδου ανορθωτών',
            'Τάση συστήματος', 'Τάση μονάδας διανομής DC', 'Τάση μπαταρίας', 'Τάση bus', 'Θερμοκρασία συσσωρευτή',
            'Αισθητήριο θερμοκρασίας περιβάλλοντος Huawei', 'Αισθητήριο υγρασίας περιβάλλοντος Huawei',
            'Θερμοκρασία μπαταρίας', 'Θερμοκρασία περιβάλλοντος', 'Θερμοκρασία ανορθωτή'
        )
        AND b.par_dt = 'XXXXXXX'
--        AND MOD(HASH(b.parameter_id), {min(25, mp.cpu_count())}) = 
"""

weather_query = f"""
    SELECT 
        b.loc_id, b.weatherid, avg(a.main_temp) as main_temp, 
        avg(a.main_humidity) as main_humidity, avg(a.wind_speed) as wind_speed
    FROM
        open_weather_map.openweathermap_final a,
        open_weather_map.nearest_station_fixed b
    WHERE a.par_dt='XXXXXXX'
        AND a.id=b.weatherid
        AND a.weather_type = 'current'
    GROUP BY b.loc_id, b.weatherid
--    AND MOD(HASH(b.weatherid), {min(25, mp.cpu_count())}) = 
"""

dslam_query = f"""
    SELECT
        dslam_id as dslam_code, outbound_median_mbps as up_traffic, inbound_median_mbps as down_traffic
     FROM 
         energy_efficiency.dslam_traffic where par_dt = 'XXXXXXX'
"""