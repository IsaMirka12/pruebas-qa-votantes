import pytest
from pages.votacion_page import RegistroPage
import time

candidatos_data = [
    {"numero": "11", "nombres": "CAMAN ORTIZ ELVIA TEODORA", "dni": "01004092", "codigo": "01004092"},
    {"numero": "30", "nombres": "CUADROS LEVANO DE SANCHEZ HERLINDA", "dni": "01001044", "codigo": "01001044"},
    {"numero": "13", "nombres": "PISCONTE PAREDES ISABEL", "dni": "01002883", "codigo": "01002883"},
    {"numero": "16", "nombres": "HUAMANI BERAMENDI KEVIN", "dni": "01004720", "codigo": "01004720"},
    {"numero": "7",  "nombres": "SUASNABAR PACAHUALA WILDER", "dni": "01004979", "codigo": "01004979"},
    {"numero": "23", "nombres": "TORRES TULUMBA BIBIANA", "dni": "01002412", "codigo": "01002412"},
    {"numero": "3",  "nombres": "COPERTINO REYES SILVIA", "dni": "01002286", "codigo": "01002286"},
    {"numero": "28", "nombres": "BERNAL SOTO EDELMIRA ESTHER", "dni": "01002936", "codigo": "01002936"},
    {"numero": "27", "nombres": "VALLADOLID MUÑOZ NAYKO JAQUELINE", "dni": "01004881", "codigo": "01004881"},
    {"numero": "24", "nombres": "CANTARO FLORES ROSA", "dni": "01004417", "codigo": "01004417"},
    {"numero": "19", "nombres": "ARCE VILLAFUERTE MANUEL CLEMENTE", "dni": "01001454", "codigo": "01001454"},
    {"numero": "29", "nombres": "SANTA CRUZ RAFAEL SEGUNDINO", "dni": "01000897", "codigo": "01000897"},
    {"numero": "25", "nombres": "BALTUANO ALVAREZ ALICIA ELIZABETH", "dni": "01001234", "codigo": "01001234"},
    {"numero": "20", "nombres": "RENGIFO MENDOZA TEOFILO CESAREO", "dni": "01004721", "codigo": "01004721"},
    {"numero": "5",  "nombres": "GUEVARA RAMOS ELVA DELINA", "dni": "01003426", "codigo": "01003426"},
    {"numero": "15", "nombres": "LIZANA MALPARTIDA CIPRIANO", "dni": "01002557", "codigo": "01002557"},
    {"numero": "12", "nombres": "JIMENEZ SAAVEDRA JOSE RICARDO", "dni": "01004485", "codigo": "01004485"},
    {"numero": "6",  "nombres": "MEJIA RAMOS WILLIAM", "dni": "01000351", "codigo": "01000351"},
    {"numero": "10", "nombres": "RUIZ TORRES JUAN CARLOS", "dni": "01002762", "codigo": "01002762"},
    {"numero": "1",  "nombres": "PAJUELO TORRES FAUSTA", "dni": "01003150", "codigo": "01003150"},
    {"numero": "17", "nombres": "LANDA ANTAYHUA GASTON FREDDY", "dni": "01004393", "codigo": "01004393"},
    {"numero": "22", "nombres": "CHUQUIRUNA REYES ROSA", "dni": "01000470", "codigo": "01000470"},
    {"numero": "9",  "nombres": "MARQUEZ TABOADA MARIA MILAGROS", "dni": "01000678", "codigo": "01000678"},
    {"numero": "26", "nombres": "VALVERDE FLORES MICHAEL", "dni": "01004275", "codigo": "01004275"},
    {"numero": "14", "nombres": "VARGAS BRICEÑO MATILDE FELICITAS", "dni": "01002880", "codigo": "01002880"},
    {"numero": "4",  "nombres": "APAZA HUAYNASI PATRICIA", "dni": "01001971", "codigo": "01001971"},
    {"numero": "21", "nombres": "RAMOS CENTENO JUAN", "dni": "01004168", "codigo": "01004168"},
    {"numero": "2",  "nombres": "MOSQUERA MAZA GUILLERMA", "dni": "01004156", "codigo": "01004156"},
    {"numero": "18", "nombres": "RODRIGUEZ DIAZ OSCAR", "dni": "01004320", "codigo": "01004320"},
    {"numero": "8",  "nombres": "SILUPU ZEGARRA VICTOR GERARDO", "dni": "01001549", "codigo": "01001549"}
]

@pytest.mark.parametrize("candidato", candidatos_data)
def test_agregar_candidato_parametrizado(logged_in_driver, user_data, candidato):

    registro = RegistroPage(logged_in_driver, user_data["base_url"])
    registro.click_candidatos()
    registro.click_agregar_candidato()
    registro.seleccionar_fecha_votacion("5")
    registro.set_nombres(candidato["nombres"])
    
    registro.set_numero(candidato["numero"])
    registro.set_dni(candidato["dni"])
    registro.set_codigo(candidato["codigo"])
    registro.click_guardar()
    time.sleep(1)
