from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

class RegistroPage(BasePage):

    candidatos_fielf = (By.XPATH, "//a[normalize-space()='Candidatos']")
    boton_agregar_candidato = (By.XPATH, "//button[normalize-space()='Agregar nuevo Candidato']")
    fecha_votacion_select = (By.XPATH, "//select[contains(@class, 'h-full rounded-l rounded-r border')]")
    nombres_field = (By.ID, "nombres")
    numero_field = (By.ID, "numero")
    dni_field = (By.ID, "dni")
    codigo_field = (By.ID, "codigo")
    guardar_btn = (By.XPATH, "//button[normalize-space()='Guardar']")

    def click_candidatos(self):
        self.wait.until(EC.element_to_be_clickable(self.candidatos_fielf)).click()
    
    def seleccionar_fecha_votacion(self, valor):
        dropdown = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//select[option[contains(text(), 'ELECCIONES')]]")
            )
        )
        select = Select(dropdown)
        try:
            select.select_by_value(valor)
        except:
            select.select_by_visible_text("ELECCIONES 2026")
 
    def click_agregar_candidato(self):
        self.wait.until(EC.element_to_be_clickable(self.boton_agregar_candidato)).click()

    def set_nombres(self, nombres):
        self.wait.until(EC.visibility_of_element_located(self.nombres_field)).send_keys(nombres)

    def set_numero(self, numero):
        self.wait.until(EC.visibility_of_element_located(self.numero_field)).send_keys(numero)
    
    def set_dni(self, dni):
        self.wait.until(EC.visibility_of_element_located(self.dni_field)).send_keys(dni)

    def set_codigo(self, codigo):
        self.wait.until(EC.visibility_of_element_located(self.codigo_field)).send_keys(codigo)

    def click_guardar(self):
        self.wait.until(EC.element_to_be_clickable(self.guardar_btn)).click()