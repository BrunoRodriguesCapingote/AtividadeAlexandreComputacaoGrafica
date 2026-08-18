from teste import definir_projecao_reta




if '__main__' == __name__:
    """#Reta lado esquerdo
    definir_projecao_reta(x_a_reta= -5.0,y_a_reta = 4.0,x_b_reta= 5.0,y_b_reta= 5.0,project_xa=0.0,project_xb= 10.0,project_ya= 0.0,project_yb= 10.0)
    #Reta lado direito
    definir_projecao_reta(x_a_reta= 1.0,y_a_reta = 5.0,x_b_reta= 15.0,y_b_reta= 5.0,project_xa=0.0,project_xb= 10.0,project_ya= 0.0,project_yb= 10.0)
    #Reta lado de baixo
    definir_projecao_reta(x_a_reta= 5.0,y_a_reta = -5.0,x_b_reta= 6.0,y_b_reta= 5.0,project_xa=0.0,project_xb= 10.0,project_ya= 0.0,project_yb= 10.0)
    #Reta lado de cima
    definir_projecao_reta( x_a_reta=5.0,y_a_reta=5.0,x_b_reta=6.0,y_b_reta=15.0,project_xa=0.0,project_xb=10.0,project_ya=0.0,project_yb=10.0)
    #Reta lado de baixo | lado de cima
    definir_projecao_reta(x_a_reta=5.0,y_a_reta=-5.0,x_b_reta=6.0,y_b_reta=15.0,project_xa=0.0,project_xb=10.0,project_ya=0.0,project_yb=10.0)
    #Reta lado de esquerdo | lado de cima
    definir_projecao_reta(x_a_reta=5.0,y_a_reta=-5.0,x_b_reta=6.0,y_b_reta=15.0,project_xa=0.0,project_xb=10.0,project_ya=0.0,project_yb=10.0)
    #Reta lado de direito | lado de cima
    definir_projecao_reta(x_a_reta=5.0,y_a_reta=-5.0,x_b_reta=6.0,y_b_reta=15.0,project_xa=0.0,project_xb=10.0,project_ya=0.0,project_yb=10.0)"""

    # Reta lado esquerdo
    definir_projecao_reta(
        x_a_reta=-5.0, y_a_reta=4.0,
        x_b_reta=5.0, y_b_reta=5.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado direito
    definir_projecao_reta(
        x_a_reta=1.0, y_a_reta=5.0,
        x_b_reta=15.0, y_b_reta=5.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado de baixo
    definir_projecao_reta(
        x_a_reta=5.0, y_a_reta=-5.0,
        x_b_reta=6.0, y_b_reta=5.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado de cima
    definir_projecao_reta(
        x_a_reta=5.0, y_a_reta=5.0,
        x_b_reta=6.0, y_b_reta=15.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado de baixo | lado de cima
    definir_projecao_reta(
        x_a_reta=5.0, y_a_reta=-5.0,
        x_b_reta=6.0, y_b_reta=15.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado esquerdo | lado direito
    definir_projecao_reta(
        x_a_reta=-5.0, y_a_reta=5.0,
        x_b_reta=15.0, y_b_reta=6.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado esquerdo | lado de cima
    definir_projecao_reta(
        x_a_reta=-5.0, y_a_reta=5.0,
        x_b_reta=5.0, y_b_reta=15.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado esquerdo | lado de baixo
    definir_projecao_reta(
        x_a_reta=-5.0, y_a_reta=5.0,
        x_b_reta=5.0, y_b_reta=-5.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado direito | lado de cima
    definir_projecao_reta(
        x_a_reta=5.0, y_a_reta=5.0,
        x_b_reta=15.0, y_b_reta=15.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Reta lado direito | lado de baixo
    definir_projecao_reta(
        x_a_reta=5.0, y_a_reta=5.0,
        x_b_reta=15.0, y_b_reta=-5.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Segmento totalmente dentro
    definir_projecao_reta(
        x_a_reta=2.0, y_a_reta=2.0,
        x_b_reta=8.0, y_b_reta=8.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Segmento totalmente fora à esquerda
    definir_projecao_reta(
        x_a_reta=-10.0, y_a_reta=2.0,
        x_b_reta=-5.0, y_b_reta=8.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Segmento totalmente fora à direita
    definir_projecao_reta(
        x_a_reta=15.0, y_a_reta=2.0,
        x_b_reta=20.0, y_b_reta=8.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Segmento totalmente acima
    definir_projecao_reta(
        x_a_reta=2.0, y_a_reta=15.0,
        x_b_reta=8.0, y_b_reta=20.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Segmento totalmente abaixo
    definir_projecao_reta(
        x_a_reta=2.0, y_a_reta=-10.0,
        x_b_reta=8.0, y_b_reta=-2.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Passa exatamente pelos cantos (0,0) e (10,10)
    definir_projecao_reta(
        x_a_reta=-20.0, y_a_reta=-20.0,
        x_b_reta=20.0, y_b_reta=20.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )

    # Passa exatamente pelos cantos (0,10) e (10,0)
    definir_projecao_reta(
        x_a_reta=-20.0, y_a_reta=20.0,
        x_b_reta=20.0, y_b_reta=-20.0,
        project_xa=0.0, project_xb=10.0,
        project_ya=0.0, project_yb=10.0
    )