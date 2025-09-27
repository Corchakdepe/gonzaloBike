from fastapi import FastAPI
import sys
from Frontend import EjecutadorCMD
from Frontend.EjecutadorExcel import EjecutadorExcel
from Frontend.VentanaSeleccionHerramienta import VentanaSeleccionHerramienta

app = FastAPI()



@app.get("/exe/{name}")
async def say_simular(name: str, number: str):
    print(number)
    comando = []
    comando.append("")  # Placeholder para argv[0]
    comando.append(name)  # Acción
    comando.append("./Datos/Marzo_Reales")  # rutaEntrada
    comando.append("./Resultados_Simulador/Marzo_Reales")  # rutaSalida
    comando.append(number)  # comando_stress como string
    comando.append("0")  # tipoStress como string
    comando.append("1")  # coste_andar como string
    comando.append("15")  # delta como string
    EjecutadorCMD.simularCMD(comando)


    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
