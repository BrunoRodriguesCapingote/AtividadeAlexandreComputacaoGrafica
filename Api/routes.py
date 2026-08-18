from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def inicio():
    return {"message": "Seja bem vindo"}


def definir_inclinacao(x_a_reta:float,x_b_reta:float,y_a_reta:float,y_b_reta:float)->float:
    return (y_b_reta-y_a_reta)/(x_b_reta-x_a_reta)

@router.get("/definir_projecao_reta")
def definir_projecao_reta(
        x_a_reta: float,
        x_b_reta: float,
        y_a_reta: float,
        y_b_reta: float,
        project_xa: float,
        project_xb: float,
        project_ya: float,
        project_yb: float
):

    try:
        m = definir_inclinacao(
            x_a_reta,
            x_b_reta,
            y_a_reta,
            y_b_reta
        )

    except ZeroDivisionError:
        print("Reta vertical")
        return {"tipo": "vertical"}

    print("\n==============================")
    print(f"A = ({x_a_reta}, {y_a_reta})")
    print(f"B = ({x_b_reta}, {y_b_reta})")
    print(f"Inclinação = {m}")

    if m == 0:
        print("Reta horizontal")
        return {"tipo": "horizontal"}

    intersecoes = []

    # ESQUERDA
    lado_esquerdo = m * (project_xa - x_a_reta) + y_a_reta

    if (
        project_ya <= lado_esquerdo <= project_yb
        and min(y_a_reta, y_b_reta)
        <= lado_esquerdo
        <= max(y_a_reta, y_b_reta)
    ):
        print("Resultado lado esquerdo:", lado_esquerdo)

        intersecoes.append({
            "lado": "esquerdo",
            "x": project_xa,
            "y": lado_esquerdo
        })

    # DIREITA
    lado_direito = m * (project_xb - x_a_reta) + y_a_reta

    if (
        project_ya <= lado_direito <= project_yb
        and min(y_a_reta, y_b_reta)
        <= lado_direito
        <= max(y_a_reta, y_b_reta)
    ):
        print("Resultado lado direito:", lado_direito)

        intersecoes.append({
            "lado": "direito",
            "x": project_xb,
            "y": lado_direito
        })

    # BAIXO
    lado_de_baixo = ((project_ya - y_a_reta) / m) + x_a_reta

    if (
        project_xa <= lado_de_baixo <= project_xb
        and min(x_a_reta, x_b_reta)
        <= lado_de_baixo
        <= max(x_a_reta, x_b_reta)
    ):
        print("Resultado lado de baixo:", lado_de_baixo)

        intersecoes.append({
            "lado": "baixo",
            "x": lado_de_baixo,
            "y": project_ya
        })

    # CIMA
    lado_de_cima = ((project_yb - y_a_reta) / m) + x_a_reta

    if (
        project_xa <= lado_de_cima <= project_xb
        and min(x_a_reta, x_b_reta)
        <= lado_de_cima
        <= max(x_a_reta, x_b_reta)
    ):
        print("Resultado lado de cima:", lado_de_cima)

        intersecoes.append({
            "lado": "cima",
            "x": lado_de_cima,
            "y": project_yb
        })

    return intersecoes