def definir_inclinacao(x_a_reta:float,x_b_reta:float,y_a_reta:float,y_b_reta:float)->float:
    return (y_b_reta-y_a_reta)/(x_b_reta-x_a_reta)


def definir_projecao_reta(x_a_reta:float,x_b_reta:float,y_a_reta:float,y_b_reta:float,project_xa: float, project_xb: float, project_ya: float, project_yb: float)->float:
    try:
        m = definir_inclinacao(x_a_reta,x_b_reta,y_a_reta,y_b_reta)
    except ZeroDivisionError:
        print("Reta vertical")
        return {"message": "Seja bem vindo"}
    print(m)
    if m == 0:
        print("Reta horizontal")
        return {"message": "Seja bem vindo"}
    print("\n==============================")
    print(f"A = ({x_a_reta}, {y_a_reta})")
    print(f"Inclinação = {m}")
    intersecoes:list = list()

    lado_esquerdo = m * (project_xa - x_a_reta) + y_a_reta
    if (project_ya <= lado_esquerdo <= project_yb and min(y_a_reta, y_b_reta) <= lado_esquerdo <= max(y_a_reta, y_b_reta)):
        m = definir_inclinacao(x_a_reta, x_b_reta, y_a_reta, y_b_reta)
        print('Resultado lado esquerdo: '+str(lado_esquerdo))
        print('Inclinação: '+str(m))
        intersecoes.append({"lado": "esquerdo","x": project_xa,"y": lado_esquerdo})
    lado_direito = m * (project_xb - x_a_reta) + y_a_reta
    if (project_ya <= lado_direito <= project_yb and min(y_a_reta, y_b_reta) <= lado_direito <= max(y_a_reta, y_b_reta)):
        m = definir_inclinacao(x_a_reta, x_b_reta, y_a_reta, y_b_reta)
        print('Resultado lado direito: '+str(lado_direito))
        print('Inclinação: '+str(m))
        intersecoes.append({"lado": "direito", "x": project_xb, "y": lado_direito})
    lado_de_baixo = ((project_ya - y_a_reta) / m) + x_a_reta
    if (project_xa <= lado_de_baixo <= project_xb and min(x_a_reta, x_b_reta) <= lado_de_baixo <= max(x_a_reta, x_b_reta)):
        m = definir_inclinacao(x_a_reta, x_b_reta, y_a_reta, y_b_reta)
        print('Resultado lado de baixo: '+str(lado_de_baixo))
        print('Inclinação: '+str(m))
        intersecoes.append({"lado": "baixo","x": lado_de_baixo,"y": project_ya})
    lado_de_cima = ((project_yb - y_a_reta) / m) + x_a_reta
    if (project_xa <= lado_de_cima <= project_xb and min(x_a_reta, x_b_reta) <= lado_de_cima <= max(x_a_reta, x_b_reta)):
        m = definir_inclinacao(x_a_reta, x_b_reta, y_a_reta, y_b_reta)
        print('Resultado lado de cima: '+str(lado_de_cima))
        print('Inclinação: '+str(m))
        intersecoes.append({"lado": "cima","x": lado_de_cima,"y": project_yb})

    return {"message": "Seja bem vindo"}