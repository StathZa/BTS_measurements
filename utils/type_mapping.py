data_types = {
    "eett": str, "site": str, "type": str, "anomaly_detection": str,
    "perifereia": str, "diamerisma": str, "tekname": str, "tek": str,
    "ak_code": str, "onu": str, "ak": str, "dslam_code": str,
    "dslam_model": str, "vendor": str, "network_element": str,
    "loc_id": str, "weatherid": str,
    "no_services": float, "egkatestimenes": float, "leitoyrgoyses": float,
    "se_vlavi": float, "eleytheres": float,
    "main_temp": float, "main_humidity": float, "wind_speed": float,
    "data_traffic": float,
}

dc_port_type = {'POTS/VOIP_VOIP': 'MSAN', 'VDSL2-SVECTOR_PSTN/ISDN': 'Super Vectoring',
                'VDSL2-VECTOR_PSTN/ISDN': 'Vectoring','ISDN/VOIP_VOIP': 'MSAN', 
                'VDSL2_PSTN/ISDN': 'VDSL','ADSL2+_PSTN': 'ADSL', 'ADSL2+_ISDN': 'ADSL', 
                'SHDSL.BIS_SHDSL': 'SHDSL', 'ADSL_PSTN': 'ADSL','MULTI-DSL_ISDN': 'ADSL', 
                'MULTI-DSL_PSTN': 'ADSL','E1-SHDSL_SHDSL': 'SHDSL','SHDSL_SHDSL': 'SHDSL', 
                'ADSL2+_I': 'ADSL', 'ADSL2+_P': 'ADSL', 'E1-SHDSL_EI': 'SHDSL', 'E1-SHDSL_S': 'SHDSL', 
                'SHDSL.BIS_S': 'SHDSL', 'SHDSL_S': 'SHDSL',  'ISDN/VOIP_V': 'MSAN', 'POTS/VOIP_V': 'MSAN', 
                'VDSL2_PI': 'VDSL', 'VDSL2-VECTOR_PI': 'Vectoring', 'VDSL2-SVECTOR_PI': 'Super Vectoring'}

dc_parameter = {'Ρεύμα ανορθωτή': 'Amperage', 'Συνολικό ρεύμα ανορθωτών': 'Amperage',
      'Ένταση ρεύματος φορτίου': 'Amperage','Ένταση εξόδου ανορθωτών': 'Amperage',
      'Τάση συστήματος': 'Voltage','Τάση μονάδας διανομής DC': 'Voltage',
      'Τάση μπαταρίας': 'Voltage',
      'Τάση bus': 'Voltage',
      'Θερμοκρασία συσσωρευτή': 'Temperature_Battery',
      'Αισθητήριο θερμοκρασίας περιβάλλοντος Huawei': 'Temperature',
      'Αισθητήριο υγρασίας περιβάλλοντος Huawei': 'Humidity',
      'Θερμοκρασία μπαταρίας': 'Temperature_Battery',
      'Θερμοκρασία περιβάλλοντος': 'Temperature',
      'Θερμοκρασία ανορθωτή': 'Temperature_Rectifier'}

dc_vendors = {'Raycap ACX RMU': 'Raycap ACX', 'Ανορθωτής Raycap ACX': 'Raycap ACX',
      'Αισθητήριο θερμοκρασίας περιβάλλοντος Huawei': 'Huawei',
      'Ομάδα ανορθωτών Huawei': 'Huawei','Μονάδα διανομής DC Huawei': 'Huawei',
      'Σύστημα DC Mitra': 'Mitra',
      'Eltek RMU': 'Eltek',
      'Raycap PCC RMU': 'Raycap PCC'}