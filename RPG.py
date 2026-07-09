# Variáveis do jogador
nome = " "
raca = 0
subraca = 0
classe = 0
nivel = 1
deslocamento = 0.0
tamanho_dado_vida = 0
quantia_dado_por_nivel = 1
vida_max = 0
visao_no_escuro = False
visao_no_escuro_distancia = 0.0
pacto = 0
ancestralidade = 0
dominio = 0
origem = 0
estilo_luta = 0
ouro = 0

# Espaços de Magia
espacos_nivel_1 = 0
espacos_nivel_2 = 0
espacos_nivel_3 = 0
espacos_nivel_4 = 0
espacos_nivel_5 = 0

# Atributos
forca = 0
destreza = 0
constituicao = 0
inteligencia = 0
sabedoria = 0
carisma = 0

# Modificadores
mod_forca = 0
mod_destreza = 0
mod_constituicao = 0
mod_inteligencia = 0
mod_sabedoria = 0
mod_carisma = 0

# Listas
idiomas = []
caracteristicas = []
proficiencias = []
vantagens = []
resistencias = []
pericias = []
truques = []
desvantagens = []
engenhocas = []
sopros = []
magias = []
inventario = []

# Variaveis de Escolha
escolha_truque = 0
escolha_idioma = 0
escolha_pericia_3 = 0
escolha_instrumento = 0
escolha_magia = 0
escolha_patrono = 0
escolha_dominio = 0
escolha_origem = 0
escolha_estilo = 0

# Outras variaveis
ferramenta_artesao = 0
idioma_extra = 0

# Escolher nome
nome = input("Qual o nome e sobrenome do seu personagem?\n")

# --------------
# ---- Raça ----
# --------------
raca = int(input("Qual a raça do seu personagem?\n1-Anão\n2-Elfo\n3-Halfling\n4-Humano\n5-Draconato\n6-Gnomo\n7-Meio-Elfo\n8-Meio-Orc\n9-Tiefling\n"))

# --- CRIAÇÃO ANÃO ---
if raca == 1:
    constituicao = constituicao + 2
    deslocamento = 7.5
    
    visao_no_escuro = True
    caracteristica_1 = "Visão no Escuro: Enxerga na penumbra a até 18m como luz plena, e no escuro como penumbra (tons de cinza)\n"
    caracteristicas.append(caracteristica_1) 
    visao_no_escuro_distancia = 18.0
    
    vantagem_1 = "Vantagem em testes de resistência contra venenos\n"
    vantagens.append(vantagem_1)
    
    resistencia_1 = "Resistência contra dano de veneno\n"
    resistencias.append(resistencia_1)
    
    proficiencia_1 = "Proficiência com machados de batalha\n"
    proficiencia_2 = "Proficiência com machadinhas\n"
    proficiencia_3 = "Proficiência com martelos leves\n"
    proficiencia_4 = "Proficiência com martelos de guerra\n"
    proficiencias.extend([proficiencia_1, proficiencia_2, proficiencia_3, proficiencia_4])
    
    while True:
        ferramenta_artesao = int(input("\nEscolha uma ferramenta de artesão para ter proficiência:\n1-Ferramentas de Ferreiro\n2-Suprimentos de Cervejeiro\n3-Ferramentas de Pedreiro\n"))

        if ferramenta_artesao == 1:
            proficiencia_5 = "Proficiência com Ferramentas de Ferreiro\n"
            break 
        elif ferramenta_artesao == 2:
            proficiencia_5 = "Proficiência com Suprimentos de Cervejeiro\n"
            break 
        elif ferramenta_artesao == 3:
            proficiencia_5 = "Proficiência com Ferramentas de Pedreiro\n"
            break 
        else:
            print("\n[ERRO] Opção inválida! Por favor, digite 1, 2 ou 3.\n")
            
    proficiencias.append(proficiencia_5)
    
    idioma_1 = "Comum\n"
    idioma_2 = "Anão\n"
    idiomas.extend([idioma_1, idioma_2])

    while True:
        subraca = int(input("\nQual a sua Sub-raça?\n1-Anão da Colina\n2-Anão da Montanha\n"))

        if subraca == 1:
            sabedoria = sabedoria + 1
            vida_max = vida_max + nivel
            break
            
        elif subraca == 2:
            forca = forca + 2
            proficiencia_6 = "Proficiência em armaduras leves\n"
            proficiencia_7 = "Proficiência em armaduras médias\n"
            proficiencias.extend([proficiencia_6, proficiencia_7])
            break
            
        else:
            print("\n[ERRO] Opção inválida! Por favor, digite 1 ou 2.\n")

# --- CRIAÇÃO ELFO ---
if raca == 2:
    destreza = destreza + 2 
    deslocamento = 9.0 

    visao_no_escuro = True 
    caracteristica_1 = "Visão no Escuro: Enxerga na penumbra a até 18m como luz plena, e no escuro como penumbra (tons de cinza)\n"
    caracteristicas.append(caracteristica_1)
    visao_no_escuro_distancia = 18.0

    pericia_1 = "Percepção"
    pericias.append(pericia_1)

    vantagem_1 = "Vantagem em teste de resistência para resistir a ser enfeitiçado\n"
    vantagens.append(vantagem_1)

    caracteristica_2 = "Magias não podem colocá-lo para dormir\n"
    caracteristicas.append(caracteristica_2)

    caracteristica_3 = "Ao invés de dormir, Elfos meditam, permanecendo semiconsciente durante 4 horas, conta como descanso longo\n"
    caracteristicas.append(caracteristica_3)

    idioma_1 = "Comum\n"
    idioma_2 = "Élfico\n"
    idiomas.extend([idioma_1, idioma_2]) 

    while True:
        subraca = int(input("\nQual a sua Sub-raça?\n1-Alto Elfo\n2-Elfo da Floresta\n3-Elfo Negro\n"))

        if subraca == 1:
            inteligencia = inteligencia + 1 
            proficiencia_1 = "Proficiência com espadas longas\n"
            proficiencia_2 = "Proficiência com espadas curtas\n"
            proficiencia_3 = "Proficiência com arcos longos\n"
            proficiencia_4 = "Proficiência com arcos curtos\n"
            proficiencias.extend([proficiencia_1, proficiencia_2, proficiencia_3, proficiencia_4]) 

            while True:
                escolha_truque = int(input("\nAlto Elfo: Escolha um truque de Mago:\n1-Amizade\n2-Ataque Certeiro\n3-Consertar\n4-Espirro Ácido\n5-Globos de Luz\n6-Ilusão Menor\n7-Luz\n8-Mãos Mágicas\n9-Mensagem\n10-Prestidigitação\n11-Proteção contra Lâminas\n12-Raio de Fogo\n13-Raio de Gelo\n14-Rajada de Veneno\n15-Toque Arrepiante\n16-Toque Chocante\n"))
                
                if escolha_truque == 1:
                    truque_1 = "Amizade"
                    break
                elif escolha_truque == 2:
                    truque_1 = "Ataque Certeiro"
                    break
                elif escolha_truque == 3:
                    truque_1 = "Consertar"
                    break
                elif escolha_truque == 4:
                    truque_1 = "Espirro Ácido"
                    break
                elif escolha_truque == 5:
                    truque_1 = "Globos de Luz"
                    break
                elif escolha_truque == 6:
                    truque_1 = "Ilusão Menor"
                    break
                elif escolha_truque == 7:
                    truque_1 = "Luz"
                    break
                elif escolha_truque == 8:
                    truque_1 = "Mãos Mágicas"
                    break
                elif escolha_truque == 9:
                    truque_1 = "Mensagem"
                    break
                elif escolha_truque == 10:
                    truque_1 = "Prestidigitação"
                    break
                elif escolha_truque == 11:
                    truque_1 = "Proteção contra Lâminas"
                    break
                elif escolha_truque == 12:
                    truque_1 = "Raio de Fogo"
                    break
                elif escolha_truque == 13:
                    truque_1 = "Raio de Gelo"
                    break
                elif escolha_truque == 14:
                    truque_1 = "Rajada de Veneno"
                    break
                elif escolha_truque == 15:
                    truque_1 = "Toque Arrepiante"
                    break
                elif escolha_truque == 16:
                    truque_1 = "Toque Chocante"
                    break
                else:
                    print("\n[ERRO] Opção inválida! Escolha um número de 1 a 16.")

            truques.append(truque_1)

            while True:
                escolha_idioma = int(input("\nAlto Elfo: Escolha um idioma extra:\n1-Anão\n2-Abissal\n3-Celestial\n4-Dialeto Subterrâneo\n5-Dracônico\n6-Gigante\n7-Gnomo\n8-Goblin\n9-Halfling\n10-Idioma Profundo\n11-Infernal\n12-Orc\n13-Primordial\n14-Silvestre\n"))
                
                if escolha_idioma == 1:
                    idioma_extra = "Anão\n"
                elif escolha_idioma == 2:
                    idioma_extra = "Abissal\n"
                elif escolha_idioma == 3:
                    idioma_extra = "Celestial\n"
                elif escolha_idioma == 4:
                    idioma_extra = "Dialeto Subterrâneo\n"
                elif escolha_idioma == 5:
                    idioma_extra = "Dracônico\n"
                elif escolha_idioma == 6:
                    idioma_extra = "Gigante\n"
                elif escolha_idioma == 7:
                    idioma_extra = "Gnomo\n"
                elif escolha_idioma == 8:
                    idioma_extra = "Goblin\n"
                elif escolha_idioma == 9:
                    idioma_extra = "Halfling\n"
                elif escolha_idioma == 10:
                    idioma_extra = "Idioma Profundo\n"
                elif escolha_idioma == 11:
                    idioma_extra = "Infernal\n"
                elif escolha_idioma == 12:
                    idioma_extra = "Orc\n"
                elif escolha_idioma == 13:
                    idioma_extra = "Primordial\n"
                elif escolha_idioma == 14:
                    idioma_extra = "Silvestre\n"
                else:
                    print("\n[ERRO] Opção inválida! Escolha um número de 1 a 14.")
                    continue

            if idioma_extra in idiomas:
                print(f"\n[ERRO] Você já possui o idioma {idioma_extra.strip()}! Escolha outro.")
                continue
            else:                 
                idiomas.append(idioma_extra)
            break

        elif subraca == 2:
            sabedoria = sabedoria + 1
            deslocamento = 10.5
            proficiencia_1 = "Proficiência com espadas longas\n"
            proficiencia_2 = "Proficiência com espadas curtas\n"
            proficiencia_3 = "Proficiência com arcos longos\n"
            proficiencia_4 = "Proficiência com arcos curtos\n"
            proficiencias.extend([proficiencia_1, proficiencia_2, proficiencia_3, proficiencia_4]) 

            caracteristica_4 = "Você pode tentar se esconder mesmo quando você está apenas levemente obscurecido por folhagem, chuva forte, neve caindo, névoa ou outro fenômeno natural\n"
            caracteristicas.append(caracteristica_4)
            break

        elif subraca == 3:
            carisma = carisma + 1
            caracteristica_4 = "Sua visão no escuro tem alcance de 36 metros\n"
            visao_no_escuro_distancia = 36.0
            caracteristicas.append(caracteristica_4)

            desvantagem_1 = "Ataque - Se o inimigo ou você está sob luz solar direta\n"
            desvantagem_2 = "Sabedoria - Se você está sob luz solar direta\n"
            desvantagem_3 = "Percepção - Se o inimigo, você, ou qualquer coisa que você está tentando perceber está sob luz solar direta\n"
            desvantagens.extend([desvantagem_1, desvantagem_2, desvantagem_3])

            truque_1 = "Globos de Luz\n"
            truques.append(truque_1)

            proficiencia_1 = "Proficiência com rapieiras\n"
            proficiencia_2 = "Proficiência com espadas curtas\n"
            proficiencia_3 = "Proficiência com bestas de mão\n"
            proficiencias.extend([proficiencia_1, proficiencia_2, proficiencia_3])
            break
            
        else:
            print("\n[ERRO] Opção inválida! Por favor, digite 1, 2 ou 3.")

# --- CRIAÇÃO HALFLING ---
if raca == 3:
    destreza = destreza + 2 
    deslocamento = 7.5

    caracteristica_1 = "Quando tirar 1 natural pode rolar o dado novamente e deve usar o novo resultado\n"
    caracteristica_2 = "Pode mover-se através do espaço de qualquer criatura que for de um tamanho maior que o seu\n"
    caracteristicas.extend([caracteristica_1, caracteristica_2])

    idioma_1 = "Comum\n"
    idioma_2 = "Halfling\n"
    idiomas.extend([idioma_1, idioma_2])

    vantagem_1 = "Vantagem em teste de resistência contra ficar amedrontado\n"
    vantagens.append(vantagem_1)

    while True:
        subraca = int(input("\nQual a sua Sub-Raça?\n1-Pés Leves\n2-Robusto\n"))

        if subraca == 1:
            carisma = carisma + 1
            caracteristica_3 = "Pode tentar se esconder mesmo quando possuir apenas a cobertura de uma criatura que for no mínimo um tamanho maior que o seu\n"
            caracteristicas.append(caracteristica_3)
            break

        elif subraca == 2:
            constituicao = constituicao + 1
            
            vantagem_2 = "Vantagem em teste de resistência contra veneno\n"
            vantagens.append(vantagem_2)

            resistencia_1 = "Resistência contra dano de veneno\n"
            resistencias.append(resistencia_1) 
            break
            
        else:
            print("\n[ERRO] Opção inválida! Por favor, digite 1 ou 2.")

# --- CRIAÇÃO HUMANO ---
if raca == 4:
    forca = forca + 1
    destreza = destreza + 1
    constituicao = constituicao + 1
    inteligencia = inteligencia + 1
    sabedoria = sabedoria + 1
    carisma = carisma + 1
    
    deslocamento = 9.0
    
    idioma_1 = "Comum\n"
    idiomas.append(idioma_1)
    
    while True:
        escolha_idioma = int(input("\nHumano: Escolha um idioma extra:\n1-Anão\n2-Abissal\n3-Celestial\n4-Dialeto Subterrâneo\n5-Dracônico\n6-Gigante\n7-Gnomo\n8-Goblin\n9-Halfling\n10-Idioma Profundo\n11-Infernal\n12-Orc\n13-Primordial\n14-Silvestre\n15-Élfico\n"))
        
        if escolha_idioma == 1:
            idioma_extra = "Anão\n"
        elif escolha_idioma == 2:
            idioma_extra = "Abissal\n"
        elif escolha_idioma == 3:
            idioma_extra = "Celestial\n"
        elif escolha_idioma == 4:
            idioma_extra = "Dialeto Subterrâneo\n"
        elif escolha_idioma == 5:
            idioma_extra = "Dracônico\n"
        elif escolha_idioma == 6:
            idioma_extra = "Gigante\n"
        elif escolha_idioma == 7:
            idioma_extra = "Gnomo\n"
        elif escolha_idioma == 8:
            idioma_extra = "Goblin\n"
        elif escolha_idioma == 9:
            idioma_extra = "Halfling\n"
        elif escolha_idioma == 10:
            idioma_extra = "Idioma Profundo\n"
        elif escolha_idioma == 11:
            idioma_extra = "Infernal\n"
        elif escolha_idioma == 12:
            idioma_extra = "Orc\n"
        elif escolha_idioma == 13:
            idioma_extra = "Primordial\n"
        elif escolha_idioma == 14:
            idioma_extra = "Silvestre\n"
        else:
            print("\n[ERRO] Opção inválida! Escolha um número de 1 a 14.")
            continue

        if idioma_extra in idiomas:
            print(f"\n[ERRO] Você já possui o idioma {idioma_extra.strip()}! Escolha outro.")
            continue
        else:                 
            idiomas.append(idioma_extra)
        break

# --- CRIAÇÃO DRACONATO ---
if raca == 5:
    forca = forca + 2
    carisma = carisma + 1
    deslocamento = 9.0

    idioma_1 = "Comum\n"
    idioma_2 = "Dracônico\n"
    idiomas.extend([idioma_1, idioma_2])

    while True:
        ancestralidade = int(input("\nDraconato: Escolha sua Ancestralidade Dracônica (define seu sopro e resistência):\n1-Azul (Eletricidade)\n2-Branco (Frio)\n3-Bronze (Eletricidade)\n4-Cobre (Ácido)\n5-Latão (Fogo)\n6-Negro (Ácido)\n7-Ouro (Fogo)\n8-Prata (Frio)\n9-Verde (Veneno)\n10-Vermelho (Fogo)\n"))

        if ancestralidade == 1:
            caracteristica_1 = "Ancestralidade Dracônica (Azul): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Eletricidade\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Eletricidade (Linha 1,5m por 9m, Teste de Destreza). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 2:
            caracteristica_1 = "Ancestralidade Dracônica (Branco): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Frio\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Frio (Cone de 4,5m, Teste de Constituição). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 3:
            caracteristica_1 = "Ancestralidade Dracônica (Bronze): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Eletricidade\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Eletricidade (Linha 1,5m por 9m, Teste de Destreza). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 4:
            caracteristica_1 = "Ancestralidade Dracônica (Cobre): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Ácido\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Ácido (Linha 1,5m por 9m, Teste de Destreza). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 5:
            caracteristica_1 = "Ancestralidade Dracônica (Latão): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Fogo\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Fogo (Linha 1,5m por 9m, Teste de Destreza). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 6:
            caracteristica_1 = "Ancestralidade Dracônica (Negro): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Ácido\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Ácido (Linha 1,5m por 9m, Teste de Destreza). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 7:
            caracteristica_1 = "Ancestralidade Dracônica (Ouro): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Fogo\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Fogo (Cone de 4,5m, Teste de Destreza). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 8:
            caracteristica_1 = "Ancestralidade Dracônica (Prata): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Frio\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Frio (Cone de 4,5m, Teste de Constituição). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 9:
            caracteristica_1 = "Ancestralidade Dracônica (Verde): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Veneno\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Veneno (Cone de 4,5m, Teste de Constituição). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        elif ancestralidade == 10:
            caracteristica_1 = "Ancestralidade Dracônica (Vermelho): Você possui uma arma de sopro e resistência a dano ligados a essa ancestralidade\n"
            caracteristicas.append(caracteristica_1)

            resistencia_1 = "Resistência contra dano de Fogo\n"
            resistencias.append(resistencia_1)

            sopro_1 = "Sopro de Fogo (Cone de 4,5m, Teste de Destreza). O dano é 2d6 no 1º nível. Requer um descanso curto ou longo para usar novamente\n"
            sopros.append(sopro_1)
            break

        else:
            print("\n[ERRO] Opção inválida! Escolha um número de 1 a 10.")

# --- CRIAÇÃO GNOMO ---
if raca == 6:
    inteligencia = inteligencia + 2
    deslocamento = 7.5

    visao_no_escuro = True 
    caracteristica_1 = "Visão no Escuro: Enxerga na penumbra a até 18m como luz plena, e no escuro como penumbra (tons de cinza)\n"
    caracteristicas.append(caracteristica_1)
    visao_no_escuro_distancia = 18.0

    vantagem_1 = "Vantagem em todos os testes de resistência de Inteligência contra magias\n"
    vantagem_2 = "Vantagem em todos os testes de resistência de Sabedoria contra magias\n"
    vantagem_3 = "Vantagem em todos os testes de resistência de Carisma contra magias\n"
    vantagens.extend([vantagem_1, vantagem_2, vantagem_3])

    idioma_1 = "Comum\n"
    idioma_2 = "Gnômico\n"
    idiomas.extend([idioma_1, idioma_2])

    while True:
        subraca = int(input("\nQual a sua Sub-Raça?\n1-Gnomo da Floresta\n2-Gnomo das Rochas\n"))

        if subraca == 1:
            destreza = destreza + 1

            truque_1 = "Ilusão Menor\n"
            truques.append(truque_1)

            caracteristica_2 = "Através de sons e gestos, você pode comunicar ideias simples para Bestas pequenas ou menores\n"
            caracteristicas.append(caracteristica_2)
            break

        elif subraca == 2:
            constituicao = constituicao + 1
            
            caracteristica_2 = "Toda vez que você fizer um teste de Inteligência (História) relacionado a itens mágicos, objetos alquímicos ou mecanismos tecnológicos, você pode adicionar o dobro do seu bônus de proficiência, ao invés de qualquer bônus de proficiência que você normalmente use\n"
            caracteristicas.append(caracteristica_2)

            proficiencia_1 = "Proficiência com as ferramentas de artesão: ferramentas de engenhoqueiro"

            caracteristica_3 = "Com ferramentas de engenhoqueiro você pode gastar 1 hora e 10 peças de ouro em materiais para construir um mecanismo Miúdo (CA 5, 1 pv). O mecanismo para de funcionar após 24 horas (a não ser que você gaste 1 hora reparando-o para manter o mecanismo funcionando), ou quando você usa sua ação para desmantelá-lo; nesse momento, você pode recuperar o material usado para criá-lo. Você pode ter até três desses mecanismos ativos ao mesmo tempo\n"
            caracteristicas.append(caracteristica_3)

            engenhoca_1 = "Brinquedo Mecânico. Esse brinquedo é um animal, monstro ou pessoa mecânica, como um sapo, rato, pássaro, dragão ou soldado. Quando colocado no chão, o brinquedo se move 1,5 metro pelo chão em cada umdos seus turnos em uma direção aleatória. Ele faz barulhos apropriados a criatura que ele representa\n"
            engenhoca_2 = "Isqueiro Mecânico. O mecanismo produz uma miniatura de chama, que você pode usar para acender uma vela, tocha ou fogueira. Usar o mecanismo requer sua ação\n"
            engenhoca_3 = "Caixa de Música. Quando aberta, essa caixa de música toca uma canção a um volume moderado. A caixa para de tocar quando alcança o fim da música ou quando é fechada\n"
            engenhocas.extend([engenhoca_1, engenhoca_2, engenhoca_3])
            break

        else:
            print("\n[ERRO] Opção inválida! Por favor, digite 1 ou 2.")

# --- CRIAÇÃO MEIO-ELFO ---
if raca == 7:
    carisma = carisma + 2
    deslocamento = 9.0

    visao_no_escuro = True 
    visao_no_escuro_distancia = 18.0

    caracteristica_1 = "Visão no Escuro: Enxerga na penumbra a até 18m como luz plena, e no escuro como penumbra (tons de cinza)\n"
    caracteristica_2 = "Ancestralidade Feérica: Magias não podem colocá-lo para dormir\n"
    caracteristicas.extend([caracteristica_1, caracteristica_2])

    vantagem_1 = "Vantagem em testes de resistência para resistir a ser enfeitiçado\n"
    vantagens.append(vantagem_1)

    idioma_1 = "Comum\n"
    idioma_2 = "Élfico\n"
    idiomas.extend([idioma_1, idioma_2])

    # --- ESCOLHA DOS 2 ATRIBUTOS EXTRAS ---
    print("\nMeio-Elfo: Você ganha +2 em Carisma por padrão.")
    while True:
        atributo_1 = int(input("Escolha o PRIMEIRO atributo para receber +1:\n1-Força\n2-Destreza\n3-Constituição\n4-Inteligência\n5-Sabedoria\n"))
        atributo_2 = int(input("Escolha o SEGUNDO atributo para receber +1 (deve ser diferente do primeiro):\n1-Força\n2-Destreza\n3-Constituição\n4-Inteligência\n5-Sabedoria\n"))

        if atributo_1 == atributo_2:
            print("\n[ERRO] Você deve escolher dois atributos diferentes!")
            continue

        if (1 <= atributo_1 <= 5) and (1 <= atributo_2 <= 5):
            
            # Aplicando o primeiro atributo
            if atributo_1 == 1:
                forca = forca + 1
            elif atributo_1 == 2:
                destreza = destreza + 1
            elif atributo_1 == 3:
                constituicao = constituicao + 1
            elif atributo_1 == 4:
                inteligencia = inteligencia + 1
            elif atributo_1 == 5:
                sabedoria = sabedoria + 1

            # Aplicando o segundo atributo
            if atributo_2 == 1:
                forca = forca + 1
            elif atributo_2 == 2:
                destreza = destreza + 1
            elif atributo_2 == 3:
                constituicao = constituicao + 1
            elif atributo_2 == 4:
                inteligencia = inteligencia + 1
            elif atributo_2 == 5:
                sabedoria = sabedoria + 1
                
            break
        else:
            print("\n[ERRO] Opção inválida! Escolha números de 1 a 5.")

    # --- ESCOLHA DE 2 PERÍCIAS EXTRAS ---
    print("\nMeio-Elfo: Versatilidade em Perícia. Você ganha proficiência em duas perícias à sua escolha.")
    
    # Primeira Perícia
    while True:
        escolha_pericia_1 = int(input("\nEscolha a PRIMEIRA perícia:\n1-Acrobacia\n2-Arcanismo\n3-Atletismo\n4-Atuação\n5-Enganação\n6-Furtividade\n7-História\n8-Intimidação\n9-Intuição\n10-Investigação\n11-Lidar com Animais\n12-Medicina\n13-Natureza\n14-Percepção\n15-Persuasão\n16-Prestidigitação\n17-Religião\n18-Sobrevivência\n"))
        
        if escolha_pericia_1 == 1:
            pericia_1 = "Acrobacia\n"
            break
        elif escolha_pericia_1 == 2:
            pericia_1 = "Arcanismo\n"
            break
        elif escolha_pericia_1 == 3:
            pericia_1 = "Atletismo\n"
            break
        elif escolha_pericia_1 == 4:
            pericia_1 = "Atuação\n"
            break
        elif escolha_pericia_1 == 5:
            pericia_1 = "Enganação\n"
            break
        elif escolha_pericia_1 == 6:
            pericia_1 = "Furtividade\n"
            break
        elif escolha_pericia_1 == 7:
            pericia_1 = "História\n"
            break
        elif escolha_pericia_1 == 8:
            pericia_1 = "Intimidação\n"
            break
        elif escolha_pericia_1 == 9:
            pericia_1 = "Intuição\n"
            break
        elif escolha_pericia_1 == 10:
            pericia_1 = "Investigação\n"
            break
        elif escolha_pericia_1 == 11:
            pericia_1 = "Lidar com Animais\n"
            break
        elif escolha_pericia_1 == 12:
            pericia_1 = "Medicina\n"
            break
        elif escolha_pericia_1 == 13:
            pericia_1 = "Natureza\n"
            break
        elif escolha_pericia_1 == 14:
            pericia_1 = "Percepção\n"
            break
        elif escolha_pericia_1 == 15:
            pericia_1 = "Persuasão\n"
            break
        elif escolha_pericia_1 == 16:
            pericia_1 = "Prestidigitação\n"
            break
        elif escolha_pericia_1 == 17:
            pericia_1 = "Religião\n"
            break
        elif escolha_pericia_1 == 18:
            pericia_1 = "Sobrevivência\n"
            break
        else:
            print("\n[ERRO] Opção inválida! Escolha um número de 1 a 18.")

    # Segunda Perícia
    while True:
        escolha_pericia_2 = int(input("\nEscolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Acrobacia\n2-Arcanismo\n3-Atletismo\n4-Atuação\n5-Enganação\n6-Furtividade\n7-História\n8-Intimidação\n9-Intuição\n10-Investigação\n11-Lidar com Animais\n12-Medicina\n13-Natureza\n14-Percepção\n15-Persuasão\n16-Prestidigitação\n17-Religião\n18-Sobrevivência\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1:
            pericia_2 = "Acrobacia\n"
            break
        elif escolha_pericia_2 == 2:
            pericia_2 = "Arcanismo\n"
            break
        elif escolha_pericia_2 == 3:
            pericia_2 = "Atletismo\n"
            break
        elif escolha_pericia_2 == 4:
            pericia_2 = "Atuação\n"
            break
        elif escolha_pericia_2 == 5:
            pericia_2 = "Enganação\n"
            break
        elif escolha_pericia_2 == 6:
            pericia_2 = "Furtividade\n"
            break
        elif escolha_pericia_2 == 7:
            pericia_2 = "História\n"
            break
        elif escolha_pericia_2 == 8:
            pericia_2 = "Intimidação\n"
            break
        elif escolha_pericia_2 == 9:
            pericia_2 = "Intuição\n"
            break
        elif escolha_pericia_2 == 10:
            pericia_2 = "Investigação\n"
            break
        elif escolha_pericia_2 == 11:
            pericia_2 = "Lidar com Animais\n"
            break
        elif escolha_pericia_2 == 12:
            pericia_2 = "Medicina\n"
            break
        elif escolha_pericia_2 == 13:
            pericia_2 = "Natureza\n"
            break
        elif escolha_pericia_2 == 14:
            pericia_2 = "Percepção\n"
            break
        elif escolha_pericia_2 == 15:
            pericia_2 = "Persuasão\n"
            break
        elif escolha_pericia_2 == 16:
            pericia_2 = "Prestidigitação\n"
            break
        elif escolha_pericia_2 == 17:
            pericia_2 = "Religião\n"
            break
        elif escolha_pericia_2 == 18:
            pericia_2 = "Sobrevivência\n"
            break
        else:
            print("\n[ERRO] Opção inválida! Escolha um número de 1 a 18.")
            
    pericias.extend([pericia_1, pericia_2])

    # --- ESCOLHA DO IDIOMA EXTRA ---
    while True:
        escolha_idioma = int(input("\nEscolha um idioma extra:\n1-Anão\n2-Abissal\n3-Celestial\n4-Dialeto Subterrâneo\n5-Dracônico\n6-Gigante\n7-Gnomo\n8-Goblin\n9-Halfling\n10-Idioma Profundo\n11-Infernal\n12-Orc\n13-Primordial\n14-Silvestre\n"))
        
        if escolha_idioma == 1:
            idioma_extra = "Anão\n"
        elif escolha_idioma == 2:
            idioma_extra = "Abissal\n"
        elif escolha_idioma == 3:
            idioma_extra = "Celestial\n"
        elif escolha_idioma == 4:
            idioma_extra = "Dialeto Subterrâneo\n"
        elif escolha_idioma == 5:
            idioma_extra = "Dracônico\n"
        elif escolha_idioma == 6:
            idioma_extra = "Gigante\n"
        elif escolha_idioma == 7:
            idioma_extra = "Gnomo\n"
        elif escolha_idioma == 8:
            idioma_extra = "Goblin\n"
        elif escolha_idioma == 9:
            idioma_extra = "Halfling\n"
        elif escolha_idioma == 10:
            idioma_extra = "Idioma Profundo\n"
        elif escolha_idioma == 11:
            idioma_extra = "Infernal\n"
        elif escolha_idioma == 12:
            idioma_extra = "Orc\n"
        elif escolha_idioma == 13:
            idioma_extra = "Primordial\n"
        elif escolha_idioma == 14:
            idioma_extra = "Silvestre\n"
        else:
            print("\n[ERRO] Opção inválida! Escolha um número de 1 a 14.")
            continue

        if idioma_extra in idiomas:
            print(f"\n[ERRO] Você já possui o idioma {idioma_extra.strip()}! Escolha outro.")
            continue
        else:                 
            idiomas.append(idioma_extra)
        break

# --- CRIAÇÃO MEIO-ORC ---
if raca == 8:
    forca = forca + 2
    constituicao = constituicao + 1
    deslocamento = 9.0

    visao_no_escuro = True 
    caracteristica_1 = "Visão no Escuro: Enxerga na penumbra a até 18m como luz plena, e no escuro como penumbra (tons de cinza)\n"
    caracteristicas.append(caracteristica_1)
    visao_no_escuro_distancia = 18.0

    pericia_1 = "Intimidação\n"
    pericias.append(pericia_1)

    caracteristica_2 = "Resistência Implacável: Quando você é reduzido a 0 pontos de vida mas não é morto instantaneamente, você pode cair para 1 ponto de vida em vez disso. Você não pode usar essa característica de novo até terminar um descanso longo\n"
    caracteristica_3 = "Ataques Selvagens: Quando você acerta um ataque crítico com uma arma corpo-a-corpo, você pode rolar um dos dados de dano da arma mais uma vez e adicioná-lo ao dano extra do acerto crítico\n"
    caracteristicas.extend([caracteristica_2, caracteristica_3])

    idioma_1 = "Comum\n"
    idioma_2 = "Orc\n"
    idiomas.extend([idioma_1, idioma_2])

# --- CRIAÇÃO TIEFLING ---
if raca == 9:
    carisma = carisma + 2
    inteligencia = inteligencia + 1
    deslocamento = 9.0

    visao_no_escuro = True 
    visao_no_escuro_distancia = 18.0
    
    caracteristica_1 = "Visão no Escuro: Enxerga na penumbra a até 18m como luz plena, e no escuro como penumbra (tons de cinza)\n"
    caracteristicas.append(caracteristica_1)

    resistencia_1 = "Resistência contra dano de Fogo\n"
    resistencias.append(resistencia_1)

    idioma_1 = "Comum\n"
    idioma_2 = "Infernal\n"
    idiomas.extend([idioma_1, idioma_2])

    truque_1 = "Taumaturgia\n"
    truques.append(truque_1)

    caracteristica_2 = "Legado Infernal (Nível 1): Você conhece o truque Taumaturgia\n"
    caracteristica_3 = "Legado Infernal (Nível 3): Você pode conjurar a magia Repreensão Infernal como uma magia de 2º nível uma vez por descanso longo\n"
    caracteristica_4 = "Legado Infernal (Nível 5): Você pode conjurar a magia Escuridão uma vez por descanso longo. Carisma é o seu atributo de conjuração para essas magias\n"
    caracteristicas.extend([caracteristica_2, caracteristica_3, caracteristica_4])

# ---------------
# --- CLASSES ---
# ---------------
classe = int(input("Qual a classe do seu personagem?\n1-Bárbaro\n2-Bardo\n3-Bruxo\n4-Clérigo\n5-Druida\n6-Feiticeiro\n7-Guerreiro\n8-Ladino\n9-Mago\n10-Monge\n11-Paladino\n12-Patrulheiro\n"))

# --- CLASSE: BÁRBARO ---
if classe == 1:
    tamanho_dado_vida = 12
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    proficiencia_classe_1 = "Proficiência em armaduras leves\n"
    proficiencia_classe_2 = "Proficiência em armaduras médias\n"
    proficiencia_classe_3 = "Proficiência em escudos\n"
    proficiencia_classe_4 = "Proficiência com armas simples\n"
    proficiencia_classe_5 = "Proficiência com armas marciais\n"
    proficiencia_classe_6 = "Proficiência em testes de resistência de Força\n"
    proficiencia_classe_7 = "Proficiência em testes de resistência de Constituição\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4, proficiencia_classe_5, proficiencia_classe_6, proficiencia_classe_7])

    caracteristica_classe_1 = "Fúria: No seu turno, você pode entrar em fúria como uma ação bônus (2 vezes por descanso longo). Você ganha vantagem em testes de Força e testes de resistência de Força, ganha um bônus de dano corpo-a-corpo (+2) e resistência a dano de concussão, perfurante e cortante\n"
    caracteristica_classe_2 = "Defesa Sem Armadura: Enquanto você não estiver usando nenhuma armadura, sua Classe de Armadura será 10 + seu modificador de Destreza + seu modificador de Constituição. Você pode usar um escudo e continuar a receber esse benefício\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

    print("\nBárbaro: Você ganha proficiência em duas perícias da lista da sua classe.")
    
    # Primeira Perícia do Bárbaro
    while True:
        escolha_pericia_1 = int(input("\nEscolha a PRIMEIRA perícia:\n1-Atletismo\n2-Intimidação\n3-Lidar com Animais\n4-Natureza\n5-Percepção\n6-Sobrevivência\n"))
        
        if escolha_pericia_1 == 1:
            pericia_classe_1 = "Atletismo\n"
            break
        elif escolha_pericia_1 == 2:
            pericia_classe_1 = "Intimidação\n"
            break
        elif escolha_pericia_1 == 3:
            pericia_classe_1 = "Lidar com Animais\n"
            break
        elif escolha_pericia_1 == 4:
            pericia_classe_1 = "Natureza\n"
            break
        elif escolha_pericia_1 == 5:
            pericia_classe_1 = "Percepção\n"
            break
        elif escolha_pericia_1 == 6:
            pericia_classe_1 = "Sobrevivência\n"
            break
        else:
            print("\n[ERRO] Opção inválida! Escolha um número de 1 a 6.")
            
    # Segunda Perícia do Bárbaro
    while True:
        escolha_pericia_2 = int(input("\nEscolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Atletismo\n2-Intimidação\n3-Lidar com Animais\n4-Natureza\n5-Percepção\n6-Sobrevivência\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1:
            pericia_classe_2 = "Atletismo\n"
            break
        elif escolha_pericia_2 == 2:
            pericia_classe_2 = "Intimidação\n"
            break
        elif escolha_pericia_2 == 3:
            pericia_classe_2 = "Lidar com Animais\n"
            break
        elif escolha_pericia_2 == 4:
            pericia_classe_2 = "Natureza\n"
            break
        elif escolha_pericia_2 == 5:
            pericia_classe_2 = "Percepção\n"
            break
        elif escolha_pericia_2 == 6:
            pericia_classe_2 = "Sobrevivência\n"
            break
        else:
            print("\n[ERRO] Opção inválida! Escolha um número de 1 a 6.")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

# --- CLASSE: BARDO ---
elif classe == 2:
    tamanho_dado_vida = 8
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    espacos_nivel_1 = 2
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência em armaduras leves\n"
    proficiencia_classe_2 = "Proficiência com armas simples\n"
    proficiencia_classe_3 = "Proficiência com bestas de mão\n"
    proficiencia_classe_4 = "Proficiência com espadas longas\n"
    proficiencia_classe_5 = "Proficiência com rapieiras\n"
    proficiencia_classe_6 = "Proficiência com espadas curtas\n"
    proficiencia_classe_7 = "Proficiência em testes de resistência de Destreza\n"
    proficiencia_classe_8 = "Proficiência em testes de resistência de Carisma\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4, proficiencia_classe_5, proficiencia_classe_6, proficiencia_classe_7, proficiencia_classe_8])

    caracteristica_classe_1 = "Inspiração de Bardo (d6): Use uma ação bônus para dar um d6 de inspiração a uma criatura até 18m\n"
    caracteristica_classe_2 = "Conjuração (Bardo): Carisma é o seu atributo de conjuração\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

    # 3 Instrumentos Musicais
    print("\nBardo: Você ganha proficiência em TRÊS instrumentos musicais à sua escolha.")
    for i in range(1, 4):
        while True:
            escolha_instrumento = int(input(f"Escolha o {i}º instrumento:\n1-Alaúde\n2-Flauta\n3-Flauta de Pã\n4-Gaita de Foles\n5-Lira\n6-Tambor\n7-Trombeta\n8-Viola\n"))
            if escolha_instrumento == 1:
                proficiencia_inst = "Proficiência com Alaúde\n"
                break
            elif escolha_instrumento == 2:
                proficiencia_inst = "Proficiência com Flauta\n"
                break
            elif escolha_instrumento == 3:
                proficiencia_inst = "Proficiência com Flauta de Pã\n"
                break
            elif escolha_instrumento == 4:
                proficiencia_inst = "Proficiência com Gaita de Foles\n"
                break
            elif escolha_instrumento == 5:
                proficiencia_inst = "Proficiência com Lira\n"
                break
            elif escolha_instrumento == 6:
                proficiencia_inst = "Proficiência com Tambor\n"
                break
            elif escolha_instrumento == 7:
                proficiencia_inst = "Proficiência com Trombeta\n"
                break
            elif escolha_instrumento == 8:
                proficiencia_inst = "Proficiência com Viola\n"
                break
            else:
                print("\n[ERRO] Opção inválida!")
        
        if i == 1:
            proficiencia_classe_9 = proficiencia_inst
        elif i == 2:
            proficiencia_classe_10 = proficiencia_inst
        elif i == 3:
            proficiencia_classe_11 = proficiencia_inst
            
    proficiencias.extend([proficiencia_classe_9, proficiencia_classe_10, proficiencia_classe_11])

    # 3 Perícias quaisquer
    print("\nBardo: Versatilidade em Perícia. Escolha TRÊS perícias QUAISQUER.")
    for i in range(1, 4):
        while True:
            escolha_pericia = int(input(f"Escolha a {i}ª perícia:\n1-Acrobacia\n2-Arcanismo\n3-Atletismo\n4-Atuação\n5-Enganação\n6-Furtividade\n7-História\n8-Intimidação\n9-Intuição\n10-Investigação\n11-Lidar com Animais\n12-Medicina\n13-Natureza\n14-Percepção\n15-Persuasão\n16-Prestidigitação\n17-Religião\n18-Sobrevivência\n"))
            if i > 1 and escolha_pericia == escolha_pericia_1:
                print("[ERRO] Você já escolheu essa perícia!")
                continue
            if i > 2 and escolha_pericia == escolha_pericia_2:
                print("[ERRO] Você já escolheu essa perícia!")
                continue

            if escolha_pericia == 1: pericia_escolhida = "Acrobacia\n"; break
            elif escolha_pericia == 2: pericia_escolhida = "Arcanismo\n"; break
            elif escolha_pericia == 3: pericia_escolhida = "Atletismo\n"; break
            elif escolha_pericia == 4: pericia_escolhida = "Atuação\n"; break
            elif escolha_pericia == 5: pericia_escolhida = "Enganação\n"; break
            elif escolha_pericia == 6: pericia_escolhida = "Furtividade\n"; break
            elif escolha_pericia == 7: pericia_escolhida = "História\n"; break
            elif escolha_pericia == 8: pericia_escolhida = "Intimidação\n"; break
            elif escolha_pericia == 9: pericia_escolhida = "Intuição\n"; break
            elif escolha_pericia == 10: pericia_escolhida = "Investigação\n"; break
            elif escolha_pericia == 11: pericia_escolhida = "Lidar com Animais\n"; break
            elif escolha_pericia == 12: pericia_escolhida = "Medicina\n"; break
            elif escolha_pericia == 13: pericia_escolhida = "Natureza\n"; break
            elif escolha_pericia == 14: pericia_escolhida = "Percepção\n"; break
            elif escolha_pericia == 15: pericia_escolhida = "Persuasão\n"; break
            elif escolha_pericia == 16: pericia_escolhida = "Prestidigitação\n"; break
            elif escolha_pericia == 17: pericia_escolhida = "Religião\n"; break
            elif escolha_pericia == 18: pericia_escolhida = "Sobrevivência\n"; break
            else: print("\n[ERRO] Inválido.")

        if i == 1:
            escolha_pericia_1 = escolha_pericia
            pericia_classe_1 = pericia_escolhida
        elif i == 2:
            escolha_pericia_2 = escolha_pericia
            pericia_classe_2 = pericia_escolhida
        elif i == 3:
            escolha_pericia_3 = escolha_pericia
            pericia_classe_3 = pericia_escolhida
            
    pericias.extend([pericia_classe_1, pericia_classe_2, pericia_classe_3])

    # 2 Truques
    print("\nBardo: Escolha DOIS truques.")
    for i in range(1, 3):
        while True:
            escolha_truque = int(input(f"Escolha o {i}º truque:\n1-Amizade\n2-Ataque Certeiro\n3-Consertar\n4-Ilusão Menor\n5-Luz\n6-Mãos Mágicas\n7-Mensagem\n8-Prestidigitação\n9-Zombaria Viciosa\n"))
            if i > 1 and escolha_truque == truque_salvo_1:
                print("[ERRO] Você já escolheu esse truque!")
                continue
            
            if escolha_truque == 1: truque_escolhido = "Amizade\n"; break
            elif escolha_truque == 2: truque_escolhido = "Ataque Certeiro\n"; break
            elif escolha_truque == 3: truque_escolhido = "Consertar\n"; break
            elif escolha_truque == 4: truque_escolhido = "Ilusão Menor\n"; break
            elif escolha_truque == 5: truque_escolhido = "Luz\n"; break
            elif escolha_truque == 6: truque_escolhido = "Mãos Mágicas\n"; break
            elif escolha_truque == 7: truque_escolhido = "Mensagem\n"; break
            elif escolha_truque == 8: truque_escolhido = "Prestidigitação\n"; break
            elif escolha_truque == 9: truque_escolhido = "Zombaria Viciosa\n"; break
            else: print("\n[ERRO] Inválido.")
            
        if i == 1:
            truque_salvo_1 = escolha_truque
            truque_classe_1 = truque_escolhido
        elif i == 2:
            truque_salvo_2 = escolha_truque
            truque_classe_2 = truque_escolhido
            
    truques.extend([truque_classe_1, truque_classe_2])

    # 4 Magias de Nível 1
    print("\nBardo: Escolha QUATRO magias de nível 1.")
    for i in range(1, 5):
        while True:
            escolha_magia = int(input(f"Escolha a {i}ª magia:\n1-Compreender Idiomas\n2-Curar Ferimentos\n3-Detectar Magia\n4-Enfeitiçar Pessoa\n5-Fogo das Fadas\n6-Identificar\n7-Onda Trovejante\n8-Palavra Curativa\n9-Queda Suave\n10-Riso Histérico de Tasha\n11-Sono\n12-Sussurros Dissonantes\n"))
            if i > 1 and escolha_magia == magia_salva_1: print("[ERRO] Já escolhida."); continue
            if i > 2 and escolha_magia == magia_salva_2: print("[ERRO] Já escolhida."); continue
            if i > 3 and escolha_magia == magia_salva_3: print("[ERRO] Já escolhida."); continue
            
            if escolha_magia == 1: magia_escolhida = "Compreender Idiomas\n"; break
            elif escolha_magia == 2: magia_escolhida = "Curar Ferimentos\n"; break
            elif escolha_magia == 3: magia_escolhida = "Detectar Magia\n"; break
            elif escolha_magia == 4: magia_escolhida = "Enfeitiçar Pessoa\n"; break
            elif escolha_magia == 5: magia_escolhida = "Fogo das Fadas\n"; break
            elif escolha_magia == 6: magia_escolhida = "Identificar\n"; break
            elif escolha_magia == 7: magia_escolhida = "Onda Trovejante\n"; break
            elif escolha_magia == 8: magia_escolhida = "Palavra Curativa\n"; break
            elif escolha_magia == 9: magia_escolhida = "Queda Suave\n"; break
            elif escolha_magia == 10: magia_escolhida = "Riso Histérico de Tasha\n"; break
            elif escolha_magia == 11: magia_escolhida = "Sono\n"; break
            elif escolha_magia == 12: magia_escolhida = "Sussurros Dissonantes\n"; break
            else: print("\n[ERRO] Inválido.")
            
        if i == 1:
            magia_salva_1 = escolha_magia
            magia_1 = magia_escolhida
        elif i == 2:
            magia_salva_2 = escolha_magia
            magia_2 = magia_escolhida
        elif i == 3:
            magia_salva_3 = escolha_magia
            magia_3 = magia_escolhida
        elif i == 4:
            magia_salva_4 = escolha_magia
            magia_4 = magia_escolhida
            
    magias.extend([magia_1, magia_2, magia_3, magia_4])

# --- CLASSE: BRUXO ---
elif classe == 3:
    tamanho_dado_vida = 8
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Bruxo possui "Magia de Pacto", tendo apenas 1 espaço no nível 1
    espacos_nivel_1 = 1
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência em armaduras leves\n"
    proficiencia_classe_2 = "Proficiência com armas simples\n"
    proficiencia_classe_3 = "Proficiência em testes de resistência de Sabedoria\n"
    proficiencia_classe_4 = "Proficiência em testes de resistência de Carisma\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4])

    caracteristica_classe_1 = "Magia de Pacto: Você pode conjurar magias de bruxo usando espaços de magia (recuperados em descanso curto). Carisma é o seu atributo de conjuração\n"
    caracteristica_classe_2 = "Patrono Sobrenatural: Você fez um pacto com uma entidade poderosa\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

    # Escolha do Patrono
    while True:
        escolha_patrono = int(input("\nBruxo: Escolha seu Patrono:\n1-Arquifada\n2-Corruptor\n3-Grande Antigo\n"))
        if escolha_patrono == 1:
            pacto = "Arquifada\n"
            caracteristica_classe_3 = "Patrono Arquifada: Sua magia vem de um ser fada. Você ganha Presença Feérica (ação para amedrontar ou enfeitiçar)\n"
            caracteristicas.append(caracteristica_classe_3)
            break
        elif escolha_patrono == 2:
            pacto = "Corruptor\n"
            caracteristica_classe_3 = "Patrono Corruptor: Sua magia vem de um ser do plano inferior. Você ganha Bênção do Obscuro (ganha PV temporário ao reduzir inimigo a 0 PV)\n"
            caracteristicas.append(caracteristica_classe_3)
            break
        elif escolha_patrono == 3:
            pacto = "Grande Antigo\n"
            caracteristica_classe_3 = "Patrono Grande Antigo: Sua magia vem de um ser insondável. Você ganha Mente Desperta (comunicação telepática a até 9m)\n"
            caracteristicas.append(caracteristica_classe_3)
            break
        else:
            print("\n[ERRO] Opção inválida!")

    # --- 2 Perícias ---
    print("\nBruxo: Você ganha proficiência em DUAS perícias da lista da sua classe.")
    # Primeira Perícia do Bruxo
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Arcanismo\n2-Enganação\n3-História\n4-Intimidação\n5-Investigação\n6-Natureza\n7-Religião\n"))
        
        if escolha_pericia_1 == 1: pericia_classe_1 = "Arcanismo\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Enganação\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "História\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Intimidação\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Investigação\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Natureza\n"; break
        elif escolha_pericia_1 == 7: pericia_classe_1 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia do Bruxo
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Arcanismo\n2-Enganação\n3-História\n4-Intimidação\n5-Investigação\n6-Natureza\n7-Religião\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1: pericia_classe_2 = "Arcanismo\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Enganação\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "História\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Intimidação\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Investigação\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Natureza\n"; break
        elif escolha_pericia_2 == 7: pericia_classe_2 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

    # --- 2 Truques ---
    print("\nBruxo: Escolha DOIS truques.")
    # Primeiro Truque
    while True:
        escolha_truque_1 = int(input("Escolha o PRIMEIRO truque:\n1-Ataque Certeiro\n2-Ilusão Menor\n3-Mãos Mágicas\n4-Prestidigitação\n5-Rajada Mística\n6-Toque Arrepiante\n"))
        
        if escolha_truque_1 == 1: truque_classe_1 = "Ataque Certeiro\n"; break
        elif escolha_truque_1 == 2: truque_classe_1 = "Ilusão Menor\n"; break
        elif escolha_truque_1 == 3: truque_classe_1 = "Mãos Mágicas\n"; break
        elif escolha_truque_1 == 4: truque_classe_1 = "Prestidigitação\n"; break
        elif escolha_truque_1 == 5: truque_classe_1 = "Rajada Mística\n"; break
        elif escolha_truque_1 == 6: truque_classe_1 = "Toque Arrepiante\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segundo Truque
    while True:
        escolha_truque_2 = int(input("Escolha o SEGUNDO truque (deve ser diferente do primeiro):\n1-Ataque Certeiro\n2-Ilusão Menor\n3-Mãos Mágicas\n4-Prestidigitação\n5-Rajada Mística\n6-Toque Arrepiante\n"))
        
        if escolha_truque_2 == escolha_truque_1:
            print("\n[ERRO] Você já escolheu esse truque! Escolha um diferente.")
            continue
            
        if escolha_truque_2 == 1: truque_classe_2 = "Ataque Certeiro\n"; break
        elif escolha_truque_2 == 2: truque_classe_2 = "Ilusão Menor\n"; break
        elif escolha_truque_2 == 3: truque_classe_2 = "Mãos Mágicas\n"; break
        elif escolha_truque_2 == 4: truque_classe_2 = "Prestidigitação\n"; break
        elif escolha_truque_2 == 5: truque_classe_2 = "Rajada Mística\n"; break
        elif escolha_truque_2 == 6: truque_classe_2 = "Toque Arrepiante\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    truques.extend([truque_classe_1, truque_classe_2])

    # --- 2 Magias de Nível 1 ---
    print("\nBruxo: Escolha DUAS magias de nível 1.")
    # Primeira Magia
    while True:
        escolha_magia_1 = int(input("Escolha a PRIMEIRA magia:\n1-Armadura de Agathys\n2-Braços de Hadar\n3-Compreender Idiomas\n4-Enfeitiçar Pessoa\n5-Proteção contra o Bem e Mal\n6-Recuo Acelerado\n"))
        
        if escolha_magia_1 == 1: magia_classe_1 = "Armadura de Agathys\n"; break
        elif escolha_magia_1 == 2: magia_classe_1 = "Braços de Hadar\n"; break
        elif escolha_magia_1 == 3: magia_classe_1 = "Compreender Idiomas\n"; break
        elif escolha_magia_1 == 4: magia_classe_1 = "Enfeitiçar Pessoa\n"; break
        elif escolha_magia_1 == 5: magia_classe_1 = "Proteção contra o Bem e Mal\n"; break
        elif escolha_magia_1 == 6: magia_classe_1 = "Recuo Acelerado\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segunda Magia
    while True:
        escolha_magia_2 = int(input("Escolha a SEGUNDA magia (deve ser diferente da primeira):\n1-Armadura de Agathys\n2-Braços de Hadar\n3-Compreender Idiomas\n4-Enfeitiçar Pessoa\n5-Proteção contra o Bem e Mal\n6-Recuo Acelerado\n"))
        
        if escolha_magia_2 == escolha_magia_1:
            print("\n[ERRO] Você já escolheu essa magia! Escolha uma diferente.")
            continue
            
        if escolha_magia_2 == 1: magia_classe_2 = "Armadura de Agathys\n"; break
        elif escolha_magia_2 == 2: magia_classe_2 = "Braços de Hadar\n"; break
        elif escolha_magia_2 == 3: magia_classe_2 = "Compreender Idiomas\n"; break
        elif escolha_magia_2 == 4: magia_classe_2 = "Enfeitiçar Pessoa\n"; break
        elif escolha_magia_2 == 5: magia_classe_2 = "Proteção contra o Bem e Mal\n"; break
        elif escolha_magia_2 == 6: magia_classe_2 = "Recuo Acelerado\n"; break
        else: print("\n[ERRO] Opção inválida!")

    magias.extend([magia_classe_1, magia_classe_2])

# --- CLASSE: CLÉRIGO ---
elif classe == 4:
    tamanho_dado_vida = 8
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Clérigo possui magia divina, começando com 2 espaços no nível 1
    espacos_nivel_1 = 2
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência em armaduras leves\n"
    proficiencia_classe_2 = "Proficiência em armaduras médias\n"
    proficiencia_classe_3 = "Proficiência em escudos\n"
    proficiencia_classe_4 = "Proficiência com armas simples\n"
    proficiencia_classe_5 = "Proficiência em testes de resistência de Sabedoria\n"
    proficiencia_classe_6 = "Proficiência em testes de resistência de Carisma\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4, proficiencia_classe_5, proficiencia_classe_6])

    caracteristica_classe_1 = "Conjuração (Clérigo): Sabedoria é o seu atributo de conjuração\n"
    caracteristica_classe_2 = "Domínio Divino: Você escolheu um domínio que define sua divindade e lhe concede magias de domínio\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

    # --- Escolha do Domínio ---
    while True:
        escolha_dominio = int(input("\nClérigo: Escolha seu Domínio Divino:\n1-Conhecimento\n2-Vida\n3-Luz\n4-Natureza\n5-Tempestade\n6-Enganação\n7-Guerra\n"))
        if escolha_dominio == 1:
            dominio = "Conhecimento\n"
            caracteristica_classe_3 = "Domínio do Conhecimento: Você aprende dois idiomas extras e tem proficiência dobrada em duas perícias de conhecimento\n"
            caracteristicas.append(caracteristica_classe_3)
            break
        elif escolha_dominio == 2:
            dominio = "Vida\n"
            caracteristica_classe_3 = "Domínio da Vida: Você ganha proficiência com armaduras pesadas e suas magias de cura são mais eficazes\n"
            caracteristicas.append(caracteristica_classe_3)
            # Adiciona armadura pesada automaticamente
            proficiencias.append("Proficiência em armaduras pesadas\n")
            break
        elif escolha_dominio == 3:
            dominio = "Luz\n"
            caracteristica_classe_3 = "Domínio da Luz: Você aprende o truque Luz e pode usar Chama Reveladora para impor desvantagem em ataques\n"
            caracteristicas.append(caracteristica_classe_3)
            truques.append("Luz\n")
            break
        elif escolha_dominio == 4:
            dominio = "Natureza\n"
            caracteristica_classe_3 = "Domínio da Natureza: Você ganha proficiência com armaduras pesadas e aprende um truque de Druida\n"
            caracteristicas.append(caracteristica_classe_3)
            proficiencias.append("Proficiência em armaduras pesadas\n")
            break
        elif escolha_dominio == 5:
            dominio = "Tempestade\n"
            caracteristica_classe_3 = "Domínio da Tempestade: Você ganha proficiência com armas marciais, armaduras pesadas e pode revidar ataques com eletricidade\n"
            caracteristicas.append(caracteristica_classe_3)
            proficiencias.extend(["Proficiência em armaduras pesadas\n", "Proficiência com armas marciais\n"])
            break
        elif escolha_dominio == 6:
            dominio = "Enganação\n"
            caracteristica_classe_3 = "Domínio da Enganação: Você pode conceder vantagem em testes de Furtividade para outra criatura\n"
            caracteristicas.append(caracteristica_classe_3)
            break
        elif escolha_dominio == 7:
            dominio = "Guerra\n"
            caracteristica_classe_3 = "Domínio da Guerra: Você ganha proficiência com armas marciais, armaduras pesadas e pode fazer ataques extras como ação bônus\n"
            caracteristicas.append(caracteristica_classe_3)
            proficiencias.extend(["Proficiência em armaduras pesadas\n", "Proficiência com armas marciais\n"])
            break
        else:
            print("\n[ERRO] Opção inválida!")

    # --- 2 Perícias ---
    print("\nClérigo: Você ganha proficiência em DUAS perícias da lista da sua classe.")
    # Primeira Perícia do Clérigo
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-História\n2-Intuição\n3-Medicina\n4-Persuasão\n5-Religião\n"))
        
        if escolha_pericia_1 == 1: pericia_classe_1 = "História\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "Medicina\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Persuasão\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia do Clérigo
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-História\n2-Intuição\n3-Medicina\n4-Persuasão\n5-Religião\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1: pericia_classe_2 = "História\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "Medicina\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Persuasão\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

    # --- 3 Truques ---
    print("\nClérigo: Escolha TRÊS truques.")
    # Primeiro Truque
    while True:
        escolha_truque_1 = int(input("Escolha o PRIMEIRO truque:\n1-Chama Sagrada\n2-Consertar\n3-Orientação\n4-Resistência\n5-Taumaturgia\n"))
        if escolha_truque_1 == 1: truque_classe_1 = "Chama Sagrada\n"; break
        elif escolha_truque_1 == 2: truque_classe_1 = "Consertar\n"; break
        elif escolha_truque_1 == 3: truque_classe_1 = "Orientação\n"; break
        elif escolha_truque_1 == 4: truque_classe_1 = "Resistência\n"; break
        elif escolha_truque_1 == 5: truque_classe_1 = "Taumaturgia\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segundo Truque
    while True:
        escolha_truque_2 = int(input("Escolha o SEGUNDO truque (deve ser diferente do primeiro):\n1-Chama Sagrada\n2-Consertar\n3-Orientação\n4-Resistência\n5-Taumaturgia\n"))
        if escolha_truque_2 == escolha_truque_1:
            print("\n[ERRO] Truque repetido!")
            continue
        if escolha_truque_2 == 1: truque_classe_2 = "Chama Sagrada\n"; break
        elif escolha_truque_2 == 2: truque_classe_2 = "Consertar\n"; break
        elif escolha_truque_2 == 3: truque_classe_2 = "Orientação\n"; break
        elif escolha_truque_2 == 4: truque_classe_2 = "Resistência\n"; break
        elif escolha_truque_2 == 5: truque_classe_2 = "Taumaturgia\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Terceiro Truque
    while True:
        escolha_truque_3 = int(input("Escolha o TERCEIRO truque (deve ser diferente dos anteriores):\n1-Chama Sagrada\n2-Consertar\n3-Orientação\n4-Resistência\n5-Taumaturgia\n"))
        if escolha_truque_3 == escolha_truque_1 or escolha_truque_3 == escolha_truque_2:
            print("\n[ERRO] Truque repetido!")
            continue
        if escolha_truque_3 == 1: truque_classe_3 = "Chama Sagrada\n"; break
        elif escolha_truque_3 == 2: truque_classe_3 = "Consertar\n"; break
        elif escolha_truque_3 == 3: truque_classe_3 = "Orientação\n"; break
        elif escolha_truque_3 == 4: truque_classe_3 = "Resistência\n"; break
        elif escolha_truque_3 == 5: truque_classe_3 = "Taumaturgia\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    truques.extend([truque_classe_1, truque_classe_2, truque_classe_3])

    # --- 2 Magias de Nível 1 Preparadas ---
    print("\nClérigo: Escolha DUAS magias de nível 1 para preparar.")
    # Primeira Magia
    while True:
        escolha_magia_1 = int(input("Escolha a PRIMEIRA magia:\n1-Bênção\n2-Comando\n3-Curar Ferimentos\n4-Escudo da Fé\n5-Infligir Ferimentos\n6-Palavra Curativa\n7-Raio Guiador\n"))
        
        if escolha_magia_1 == 1: magia_classe_1 = "Bênção\n"; break
        elif escolha_magia_1 == 2: magia_classe_1 = "Comando\n"; break
        elif escolha_magia_1 == 3: magia_classe_1 = "Curar Ferimentos\n"; break
        elif escolha_magia_1 == 4: magia_classe_1 = "Escudo da Fé\n"; break
        elif escolha_magia_1 == 5: magia_classe_1 = "Infligir Ferimentos\n"; break
        elif escolha_magia_1 == 6: magia_classe_1 = "Palavra Curativa\n"; break
        elif escolha_magia_1 == 7: magia_classe_1 = "Raio Guiador\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segunda Magia
    while True:
        escolha_magia_2 = int(input("Escolha a SEGUNDA magia (deve ser diferente da primeira):\n1-Bênção\n2-Comando\n3-Curar Ferimentos\n4-Escudo da Fé\n5-Infligir Ferimentos\n6-Palavra Curativa\n7-Raio Guiador\n"))
        
        if escolha_magia_2 == escolha_magia_1:
            print("\n[ERRO] Você já escolheu essa magia! Escolha uma diferente.")
            continue
            
        if escolha_magia_2 == 1: magia_classe_2 = "Bênção\n"; break
        elif escolha_magia_2 == 2: magia_classe_2 = "Comando\n"; break
        elif escolha_magia_2 == 3: magia_classe_2 = "Curar Ferimentos\n"; break
        elif escolha_magia_2 == 4: magia_classe_2 = "Escudo da Fé\n"; break
        elif escolha_magia_2 == 5: magia_classe_2 = "Infligir Ferimentos\n"; break
        elif escolha_magia_2 == 6: magia_classe_2 = "Palavra Curativa\n"; break
        elif escolha_magia_2 == 7: magia_classe_2 = "Raio Guiador\n"; break
        else: print("\n[ERRO] Opção inválida!")

    magias.extend([magia_classe_1, magia_classe_2])

# --- CLASSE: DRUIDA ---
elif classe == 5:
    tamanho_dado_vida = 8
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Druida possui magia da natureza, começando com 2 espaços no nível 1
    espacos_nivel_1 = 2
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência em armaduras leves e médias (não metálicas)\n"
    proficiencia_classe_2 = "Proficiência em escudos (não metálicos)\n"
    proficiencia_classe_3 = "Proficiência com clavas, adagas, dardos, azagaias, maças, bordões, cimitarras, foices cortantes, fundas e lanças\n"
    proficiencia_classe_4 = "Proficiência com Kit de Herborismo\n"
    proficiencia_classe_5 = "Proficiência em testes de resistência de Inteligência\n"
    proficiencia_classe_6 = "Proficiência em testes de resistência de Sabedoria\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4, proficiencia_classe_5, proficiencia_classe_6])

    caracteristica_classe_1 = "Conjuração (Druida): Sabedoria é o seu atributo de conjuração\n"
    caracteristica_classe_2 = "Druídico: Você conhece o idioma secreto dos druidas\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])
    
    # O Druida ganha um idioma automaticamente
    idiomas.append("Druídico\n")

    # --- 2 Perícias ---
    print("\nDruida: Você ganha proficiência em DUAS perícias da lista da sua classe.")
    # Primeira Perícia do Druida
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Arcanismo\n2-Lidar com Animais\n3-Intuição\n4-Medicina\n5-Natureza\n6-Percepção\n7-Religião\n8-Sobrevivência\n"))
        
        if escolha_pericia_1 == 1: pericia_classe_1 = "Arcanismo\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Lidar com Animais\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Medicina\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Natureza\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Percepção\n"; break
        elif escolha_pericia_1 == 7: pericia_classe_1 = "Religião\n"; break
        elif escolha_pericia_1 == 8: pericia_classe_1 = "Sobrevivência\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia do Druida
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Arcanismo\n2-Lidar com Animais\n3-Intuição\n4-Medicina\n5-Natureza\n6-Percepção\n7-Religião\n8-Sobrevivência\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1: pericia_classe_2 = "Arcanismo\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Lidar com Animais\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Medicina\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Natureza\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Percepção\n"; break
        elif escolha_pericia_2 == 7: pericia_classe_2 = "Religião\n"; break
        elif escolha_pericia_2 == 8: pericia_classe_2 = "Sobrevivência\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

    # --- 2 Truques ---
    print("\nDruida: Escolha DOIS truques.")
    # Primeiro Truque
    while True:
        escolha_truque_1 = int(input("Escolha o PRIMEIRO truque:\n1-Bordão Mágico\n2-Chicote de Espinhos\n3-Criar Chamas\n4-Orientação\n5-Rajada de Veneno\n6-Resistência\n"))
        if escolha_truque_1 == 1: truque_classe_1 = "Bordão Mágico\n"; break
        elif escolha_truque_1 == 2: truque_classe_1 = "Chicote de Espinhos\n"; break
        elif escolha_truque_1 == 3: truque_classe_1 = "Criar Chamas\n"; break
        elif escolha_truque_1 == 4: truque_classe_1 = "Orientação\n"; break
        elif escolha_truque_1 == 5: truque_classe_1 = "Rajada de Veneno\n"; break
        elif escolha_truque_1 == 6: truque_classe_1 = "Resistência\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segundo Truque
    while True:
        escolha_truque_2 = int(input("Escolha o SEGUNDO truque (deve ser diferente do primeiro):\n1-Bordão Mágico\n2-Chicote de Espinhos\n3-Criar Chamas\n4-Orientação\n5-Rajada de Veneno\n6-Resistência\n"))
        if escolha_truque_2 == escolha_truque_1:
            print("\n[ERRO] Truque repetido!")
            continue
        if escolha_truque_2 == 1: truque_classe_2 = "Bordão Mágico\n"; break
        elif escolha_truque_2 == 2: truque_classe_2 = "Chicote de Espinhos\n"; break
        elif escolha_truque_2 == 3: truque_classe_2 = "Criar Chamas\n"; break
        elif escolha_truque_2 == 4: truque_classe_2 = "Orientação\n"; break
        elif escolha_truque_2 == 5: truque_classe_2 = "Rajada de Veneno\n"; break
        elif escolha_truque_2 == 6: truque_classe_2 = "Resistência\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    truques.extend([truque_classe_1, truque_classe_2])

    # --- 2 Magias de Nível 1 Preparadas ---
    print("\nDruida: Escolha DUAS magias de nível 1 para preparar.")
    # Primeira Magia
    while True:
        escolha_magia_1 = int(input("Escolha a PRIMEIRA magia:\n1-Amizade Animal\n2-Bom Fruto\n3-Curar Ferimentos\n4-Fogo das Fadas\n5-Onda Trovejante\n6-Palavra Curativa\n"))
        
        if escolha_magia_1 == 1: magia_classe_1 = "Amizade Animal\n"; break
        elif escolha_magia_1 == 2: magia_classe_1 = "Bom Fruto\n"; break
        elif escolha_magia_1 == 3: magia_classe_1 = "Curar Ferimentos\n"; break
        elif escolha_magia_1 == 4: magia_classe_1 = "Fogo das Fadas\n"; break
        elif escolha_magia_1 == 5: magia_classe_1 = "Onda Trovejante\n"; break
        elif escolha_magia_1 == 6: magia_classe_1 = "Palavra Curativa\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segunda Magia
    while True:
        escolha_magia_2 = int(input("Escolha a SEGUNDA magia (deve ser diferente da primeira):\n1-Amizade Animal\n2-Bom Fruto\n3-Curar Ferimentos\n4-Fogo das Fadas\n5-Onda Trovejante\n6-Palavra Curativa\n"))
        
        if escolha_magia_2 == escolha_magia_1:
            print("\n[ERRO] Você já escolheu essa magia! Escolha uma diferente.")
            continue
            
        if escolha_magia_2 == 1: magia_classe_2 = "Amizade Animal\n"; break
        elif escolha_magia_2 == 2: magia_classe_2 = "Bom Fruto\n"; break
        elif escolha_magia_2 == 3: magia_classe_2 = "Curar Ferimentos\n"; break
        elif escolha_magia_2 == 4: magia_classe_2 = "Fogo das Fadas\n"; break
        elif escolha_magia_2 == 5: magia_classe_2 = "Onda Trovejante\n"; break
        elif escolha_magia_2 == 6: magia_classe_2 = "Palavra Curativa\n"; break
        else: print("\n[ERRO] Opção inválida!")

    magias.extend([magia_classe_1, magia_classe_2])

# --- CLASSE: FEITICEIRO ---
elif classe == 6:
    tamanho_dado_vida = 6
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Feiticeiro possui magia inata, começando com 2 espaços no nível 1
    espacos_nivel_1 = 2
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência com adagas, dardos, fundas, bordões e bestas leves\n"
    proficiencia_classe_2 = "Proficiência em testes de resistência de Constituição\n"
    proficiencia_classe_3 = "Proficiência em testes de resistência de Carisma\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3])

    caracteristica_classe_1 = "Conjuração (Feiticeiro): Carisma é o seu atributo de conjuração\n"
    caracteristica_classe_2 = "Origem de Feitiçaria: Sua magia vem de uma linhagem ou influência mágica inata\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

    # --- Escolha da Origem de Feitiçaria ---
    while True:
        escolha_origem = int(input("\nFeiticeiro: Escolha sua Origem de Feitiçaria:\n1-Linhagem Dracônica\n2-Magia Selvagem\n"))
        if escolha_origem == 1:
            origem = "Linhagem Dracônica\n"
            caracteristica_classe_3 = "Resiliência Dracônica: Seu máximo de pontos de vida aumenta em 1. Sua CA sem armadura é 13 + modificador de Destreza\n"
            caracteristicas.append(caracteristica_classe_3)
            idiomas.append("Dracônico\n")
            vida_max = vida_max + 1 # Bônus de vida da Linhagem Dracônica
            break
        elif escolha_origem == 2:
            origem = "Magia Selvagem\n"
            caracteristica_classe_3 = "Surto de Magia Selvagem: Suas magias podem causar efeitos imprevisíveis\n"
            caracteristica_classe_4 = "Marés de Caos: Você pode ganhar vantagem em uma jogada (1/descanso longo), mas o Mestre pode forçar um Surto de Magia depois\n"
            caracteristicas.extend([caracteristica_classe_3, caracteristica_classe_4])
            break
        else:
            print("\n[ERRO] Opção inválida!")

    # --- 2 Perícias ---
    print("\nFeiticeiro: Você ganha proficiência em DUAS perícias da lista da sua classe.")
    # Primeira Perícia
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Arcanismo\n2-Enganação\n3-Intimidação\n4-Intuição\n5-Persuasão\n6-Religião\n"))
        
        if escolha_pericia_1 == 1: pericia_classe_1 = "Arcanismo\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Enganação\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "Intimidação\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Persuasão\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Arcanismo\n2-Enganação\n3-Intimidação\n4-Intuição\n5-Persuasão\n6-Religião\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1: pericia_classe_2 = "Arcanismo\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Enganação\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "Intimidação\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Persuasão\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

    # --- 4 Truques ---
    print("\nFeiticeiro: Escolha QUATRO truques.")
    # Primeiro Truque
    while True:
        escolha_truque_1 = int(input("Escolha o PRIMEIRO truque:\n1-Ataque Certeiro\n2-Raio de Fogo\n3-Raio de Gelo\n4-Ilusão Menor\n5-Mãos Mágicas\n6-Prestidigitação\n7-Toque Chocante\n8-Mensagem\n"))
        if escolha_truque_1 == 1: truque_classe_1 = "Ataque Certeiro\n"; break
        elif escolha_truque_1 == 2: truque_classe_1 = "Raio de Fogo\n"; break
        elif escolha_truque_1 == 3: truque_classe_1 = "Raio de Gelo\n"; break
        elif escolha_truque_1 == 4: truque_classe_1 = "Ilusão Menor\n"; break
        elif escolha_truque_1 == 5: truque_classe_1 = "Mãos Mágicas\n"; break
        elif escolha_truque_1 == 6: truque_classe_1 = "Prestidigitação\n"; break
        elif escolha_truque_1 == 7: truque_classe_1 = "Toque Chocante\n"; break
        elif escolha_truque_1 == 8: truque_classe_1 = "Mensagem\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segundo Truque
    while True:
        escolha_truque_2 = int(input("Escolha o SEGUNDO truque:\n1-Ataque Certeiro\n2-Raio de Fogo\n3-Raio de Gelo\n4-Ilusão Menor\n5-Mãos Mágicas\n6-Prestidigitação\n7-Toque Chocante\n8-Mensagem\n"))
        if escolha_truque_2 == escolha_truque_1:
            print("\n[ERRO] Truque repetido!")
            continue
        if escolha_truque_2 == 1: truque_classe_2 = "Ataque Certeiro\n"; break
        elif escolha_truque_2 == 2: truque_classe_2 = "Raio de Fogo\n"; break
        elif escolha_truque_2 == 3: truque_classe_2 = "Raio de Gelo\n"; break
        elif escolha_truque_2 == 4: truque_classe_2 = "Ilusão Menor\n"; break
        elif escolha_truque_2 == 5: truque_classe_2 = "Mãos Mágicas\n"; break
        elif escolha_truque_2 == 6: truque_classe_2 = "Prestidigitação\n"; break
        elif escolha_truque_2 == 7: truque_classe_2 = "Toque Chocante\n"; break
        elif escolha_truque_2 == 8: truque_classe_2 = "Mensagem\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Terceiro Truque
    while True:
        escolha_truque_3 = int(input("Escolha o TERCEIRO truque:\n1-Ataque Certeiro\n2-Raio de Fogo\n3-Raio de Gelo\n4-Ilusão Menor\n5-Mãos Mágicas\n6-Prestidigitação\n7-Toque Chocante\n8-Mensagem\n"))
        if escolha_truque_3 in [escolha_truque_1, escolha_truque_2]:
            print("\n[ERRO] Truque repetido!")
            continue
        if escolha_truque_3 == 1: truque_classe_3 = "Ataque Certeiro\n"; break
        elif escolha_truque_3 == 2: truque_classe_3 = "Raio de Fogo\n"; break
        elif escolha_truque_3 == 3: truque_classe_3 = "Raio de Gelo\n"; break
        elif escolha_truque_3 == 4: truque_classe_3 = "Ilusão Menor\n"; break
        elif escolha_truque_3 == 5: truque_classe_3 = "Mãos Mágicas\n"; break
        elif escolha_truque_3 == 6: truque_classe_3 = "Prestidigitação\n"; break
        elif escolha_truque_3 == 7: truque_classe_3 = "Toque Chocante\n"; break
        elif escolha_truque_3 == 8: truque_classe_3 = "Mensagem\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Quarto Truque
    while True:
        escolha_truque_4 = int(input("Escolha o QUARTO truque:\n1-Ataque Certeiro\n2-Raio de Fogo\n3-Raio de Gelo\n4-Ilusão Menor\n5-Mãos Mágicas\n6-Prestidigitação\n7-Toque Chocante\n8-Mensagem\n"))
        if escolha_truque_4 in [escolha_truque_1, escolha_truque_2, escolha_truque_3]:
            print("\n[ERRO] Truque repetido!")
            continue
        if escolha_truque_4 == 1: truque_classe_4 = "Ataque Certeiro\n"; break
        elif escolha_truque_4 == 2: truque_classe_4 = "Raio de Fogo\n"; break
        elif escolha_truque_4 == 3: truque_classe_4 = "Raio de Gelo\n"; break
        elif escolha_truque_4 == 4: truque_classe_4 = "Ilusão Menor\n"; break
        elif escolha_truque_4 == 5: truque_classe_4 = "Mãos Mágicas\n"; break
        elif escolha_truque_4 == 6: truque_classe_4 = "Prestidigitação\n"; break
        elif escolha_truque_4 == 7: truque_classe_4 = "Toque Chocante\n"; break
        elif escolha_truque_4 == 8: truque_classe_4 = "Mensagem\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    truques.extend([truque_classe_1, truque_classe_2, truque_classe_3, truque_classe_4])

    # --- 2 Magias de Nível 1 ---
    print("\nFeiticeiro: Escolha DUAS magias de nível 1 conhecidas.")
    # Primeira Magia
    while True:
        escolha_magia_1 = int(input("Escolha a PRIMEIRA magia:\n1-Armadura Mágica\n2-Escudo Arcano\n3-Mãos Flamejantes\n4-Mísseis Mágicos\n5-Onda Trovejante\n6-Sono\n"))
        
        if escolha_magia_1 == 1: magia_classe_1 = "Armadura Mágica\n"; break
        elif escolha_magia_1 == 2: magia_classe_1 = "Escudo Arcano\n"; break
        elif escolha_magia_1 == 3: magia_classe_1 = "Mãos Flamejantes\n"; break
        elif escolha_magia_1 == 4: magia_classe_1 = "Mísseis Mágicos\n"; break
        elif escolha_magia_1 == 5: magia_classe_1 = "Onda Trovejante\n"; break
        elif escolha_magia_1 == 6: magia_classe_1 = "Sono\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segunda Magia
    while True:
        escolha_magia_2 = int(input("Escolha a SEGUNDA magia (deve ser diferente da primeira):\n1-Armadura Mágica\n2-Escudo Arcano\n3-Mãos Flamejantes\n4-Mísseis Mágicos\n5-Onda Trovejante\n6-Sono\n"))
        
        if escolha_magia_2 == escolha_magia_1:
            print("\n[ERRO] Você já escolheu essa magia! Escolha uma diferente.")
            continue
            
        if escolha_magia_2 == 1: magia_classe_2 = "Armadura Mágica\n"; break
        elif escolha_magia_2 == 2: magia_classe_2 = "Escudo Arcano\n"; break
        elif escolha_magia_2 == 3: magia_classe_2 = "Mãos Flamejantes\n"; break
        elif escolha_magia_2 == 4: magia_classe_2 = "Mísseis Mágicos\n"; break
        elif escolha_magia_2 == 5: magia_classe_2 = "Onda Trovejante\n"; break
        elif escolha_magia_2 == 6: magia_classe_2 = "Sono\n"; break
        else: print("\n[ERRO] Opção inválida!")

    magias.extend([magia_classe_1, magia_classe_2])

# --- CLASSE: GUERREIRO ---
elif classe == 7:
    tamanho_dado_vida = 10
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Guerreiro não possui magia, zerando espaços para evitar erros
    espacos_nivel_1 = 0
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência em todas as armaduras e escudos\n"
    proficiencia_classe_2 = "Proficiência em armas simples e marciais\n"
    proficiencia_classe_3 = "Proficiência em testes de resistência de Força\n"
    proficiencia_classe_4 = "Proficiência em testes de resistência de Constituição\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4])

    caracteristica_classe_1 = "Retomar o Fôlego: Você pode usar uma ação bônus para recuperar 1d10 + seu nível de guerreiro em PV (1 uso por descanso curto ou longo)\n"
    caracteristicas.append(caracteristica_classe_1)

    # --- Escolha do Estilo de Luta ---
    while True:
        escolha_estilo = int(input("\nGuerreiro: Escolha seu Estilo de Luta:\n1-Arquearia\n2-Defesa\n3-Duelo\n4-Combate com Armas Grandes\n5-Proteção\n6-Combate com Duas Armas\n"))
        
        if escolha_estilo == 1:
            estilo_luta = "Arquearia\n"
            caracteristica_classe_2 = "Estilo de Luta (Arquearia): Você ganha +2 de bônus nas jogadas de ataque com armas à distância\n"
            caracteristicas.append(caracteristica_classe_2)
            break
        elif escolha_estilo == 2:
            estilo_luta = "Defesa\n"
            caracteristica_classe_2 = "Estilo de Luta (Defesa): Enquanto estiver usando armadura, você ganha +1 de bônus na sua CA\n"
            caracteristicas.append(caracteristica_classe_2)
            break
        elif escolha_estilo == 3:
            estilo_luta = "Duelo\n"
            caracteristica_classe_2 = "Estilo de Luta (Duelo): Quando empunhar uma arma corpo-a-corpo em uma mão e nenhuma outra arma, você ganha +2 nas jogadas de dano com essa arma\n"
            caracteristicas.append(caracteristica_classe_2)
            break
        elif escolha_estilo == 4:
            estilo_luta = "Combate com Armas Grandes\n"
            caracteristica_classe_2 = "Estilo de Luta (Armas Grandes): Você pode rolar novamente um 1 ou 2 no dado de dano de um ataque com arma corpo-a-corpo que esteja segurando com as duas mãos\n"
            caracteristicas.append(caracteristica_classe_2)
            break
        elif escolha_estilo == 5:
            estilo_luta = "Proteção\n"
            caracteristica_classe_2 = "Estilo de Luta (Proteção): Quando uma criatura atacar um alvo adjacente a você, você pode usar sua reação para impor desvantagem (precisa usar escudo)\n"
            caracteristicas.append(caracteristica_classe_2)
            break
        elif escolha_estilo == 6:
            estilo_luta = "Combate com Duas Armas\n"
            caracteristica_classe_2 = "Estilo de Luta (Duas Armas): Quando lutar com duas armas, você pode adicionar seu modificador de habilidade ao dano do segundo ataque\n"
            caracteristicas.append(caracteristica_classe_2)
            break
        else:
            print("\n[ERRO] Opção inválida!")

    # --- 2 Perícias ---
    print("\nGuerreiro: Você ganha proficiência em DUAS perícias da lista da sua classe.")
    # Primeira Perícia
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Acrobacia\n2-Atletismo\n3-História\n4-Intimidação\n5-Intuição\n6-Lidar com Animais\n7-Percepção\n8-Sobrevivência\n"))
        
        if escolha_pericia_1 == 1: pericia_classe_1 = "Acrobacia\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Atletismo\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "História\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Intimidação\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Lidar com Animais\n"; break
        elif escolha_pericia_1 == 7: pericia_classe_1 = "Percepção\n"; break
        elif escolha_pericia_1 == 8: pericia_classe_1 = "Sobrevivência\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Acrobacia\n2-Atletismo\n3-História\n4-Intimidação\n5-Intuição\n6-Lidar com Animais\n7-Percepção\n8-Sobrevivência\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1: pericia_classe_2 = "Acrobacia\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Atletismo\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "História\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Intimidação\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Lidar com Animais\n"; break
        elif escolha_pericia_2 == 7: pericia_classe_2 = "Percepção\n"; break
        elif escolha_pericia_2 == 8: pericia_classe_2 = "Sobrevivência\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

# --- CLASSE: LADINO ---
elif classe == 8:
    tamanho_dado_vida = 8
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Ladino não possui magia no nível 1, zerando espaços para evitar erros
    espacos_nivel_1 = 0
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência em armaduras leves\n"
    proficiencia_classe_2 = "Proficiência com armas simples, bestas de mão, espadas longas, rapieiras e espadas curtas\n"
    proficiencia_classe_3 = "Proficiência com Ferramentas de Ladrão\n"
    proficiencia_classe_4 = "Proficiência em testes de resistência de Destreza\n"
    proficiencia_classe_5 = "Proficiência em testes de resistência de Inteligência\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4, proficiencia_classe_5])

    caracteristica_classe_1 = "Especialização: Escolha duas de suas proficiências em perícias (ou ferramentas de ladrão). Seu bônus de proficiência é dobrado em testes com elas\n"
    caracteristica_classe_2 = "Ataque Furtivo (1d6): Uma vez por turno, você pode causar 1d6 de dano extra em uma criatura que você atingir, desde que tenha vantagem no ataque ou um aliado esteja adjacente ao alvo\n"
    caracteristica_classe_3 = "Gíria de Ladrão: Você entende e pode se comunicar usando a linguagem secreta dos ladinos\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2, caracteristica_classe_3])

    # O Ladino ganha o idioma Gíria de Ladrão automaticamente
    idiomas.append("Gíria de Ladrão\n")

    # --- 4 Perícias ---
    print("\nLadino: Você ganha proficiência em QUATRO perícias da lista da sua classe.")
    
    # Primeira Perícia
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Acrobacia\n2-Atletismo\n3-Atuação\n4-Enganação\n5-Furtividade\n6-Intimidação\n7-Intuição\n8-Investigação\n9-Percepção\n10-Persuasão\n11-Prestidigitação\n"))
        if escolha_pericia_1 == 1: pericia_classe_1 = "Acrobacia\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Atletismo\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "Atuação\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Enganação\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Furtividade\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Intimidação\n"; break
        elif escolha_pericia_1 == 7: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 8: pericia_classe_1 = "Investigação\n"; break
        elif escolha_pericia_1 == 9: pericia_classe_1 = "Percepção\n"; break
        elif escolha_pericia_1 == 10: pericia_classe_1 = "Persuasão\n"; break
        elif escolha_pericia_1 == 11: pericia_classe_1 = "Prestidigitação\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia:\n1-Acrobacia\n2-Atletismo\n3-Atuação\n4-Enganação\n5-Furtividade\n6-Intimidação\n7-Intuição\n8-Investigação\n9-Percepção\n10-Persuasão\n11-Prestidigitação\n"))
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
        if escolha_pericia_2 == 1: pericia_classe_2 = "Acrobacia\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Atletismo\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "Atuação\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Enganação\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Furtividade\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Intimidação\n"; break
        elif escolha_pericia_2 == 7: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 8: pericia_classe_2 = "Investigação\n"; break
        elif escolha_pericia_2 == 9: pericia_classe_2 = "Percepção\n"; break
        elif escolha_pericia_2 == 10: pericia_classe_2 = "Persuasão\n"; break
        elif escolha_pericia_2 == 11: pericia_classe_2 = "Prestidigitação\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Terceira Perícia
    while True:
        escolha_pericia_3 = int(input("Escolha a TERCEIRA perícia:\n1-Acrobacia\n2-Atletismo\n3-Atuação\n4-Enganação\n5-Furtividade\n6-Intimidação\n7-Intuição\n8-Investigação\n9-Percepção\n10-Persuasão\n11-Prestidigitação\n"))
        if escolha_pericia_3 in [escolha_pericia_1, escolha_pericia_2]:
            print("\n[ERRO] Perícia repetida! Escolha uma diferente.")
            continue
        if escolha_pericia_3 == 1: pericia_classe_3 = "Acrobacia\n"; break
        elif escolha_pericia_3 == 2: pericia_classe_3 = "Atletismo\n"; break
        elif escolha_pericia_3 == 3: pericia_classe_3 = "Atuação\n"; break
        elif escolha_pericia_3 == 4: pericia_classe_3 = "Enganação\n"; break
        elif escolha_pericia_3 == 5: pericia_classe_3 = "Furtividade\n"; break
        elif escolha_pericia_3 == 6: pericia_classe_3 = "Intimidação\n"; break
        elif escolha_pericia_3 == 7: pericia_classe_3 = "Intuição\n"; break
        elif escolha_pericia_3 == 8: pericia_classe_3 = "Investigação\n"; break
        elif escolha_pericia_3 == 9: pericia_classe_3 = "Percepção\n"; break
        elif escolha_pericia_3 == 10: pericia_classe_3 = "Persuasão\n"; break
        elif escolha_pericia_3 == 11: pericia_classe_3 = "Prestidigitação\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Quarta Perícia
    while True:
        escolha_pericia_4 = int(input("Escolha a QUARTA perícia:\n1-Acrobacia\n2-Atletismo\n3-Atuação\n4-Enganação\n5-Furtividade\n6-Intimidação\n7-Intuição\n8-Investigação\n9-Percepção\n10-Persuasão\n11-Prestidigitação\n"))
        if escolha_pericia_4 in [escolha_pericia_1, escolha_pericia_2, escolha_pericia_3]:
            print("\n[ERRO] Perícia repetida! Escolha uma diferente.")
            continue
        if escolha_pericia_4 == 1: pericia_classe_4 = "Acrobacia\n"; break
        elif escolha_pericia_4 == 2: pericia_classe_4 = "Atletismo\n"; break
        elif escolha_pericia_4 == 3: pericia_classe_4 = "Atuação\n"; break
        elif escolha_pericia_4 == 4: pericia_classe_4 = "Enganação\n"; break
        elif escolha_pericia_4 == 5: pericia_classe_4 = "Furtividade\n"; break
        elif escolha_pericia_4 == 6: pericia_classe_4 = "Intimidação\n"; break
        elif escolha_pericia_4 == 7: pericia_classe_4 = "Intuição\n"; break
        elif escolha_pericia_4 == 8: pericia_classe_4 = "Investigação\n"; break
        elif escolha_pericia_4 == 9: pericia_classe_4 = "Percepção\n"; break
        elif escolha_pericia_4 == 10: pericia_classe_4 = "Persuasão\n"; break
        elif escolha_pericia_4 == 11: pericia_classe_4 = "Prestidigitação\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2, pericia_classe_3, pericia_classe_4])

# --- CLASSE: MAGO ---
elif classe == 9:
    tamanho_dado_vida = 6
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Mago possui magia arcana através de estudo, começando com 2 espaços no nível 1
    espacos_nivel_1 = 2
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência com adagas, dardos, fundas, bordões e bestas leves\n"
    proficiencia_classe_2 = "Proficiência em testes de resistência de Inteligência\n"
    proficiencia_classe_3 = "Proficiência em testes de resistência de Sabedoria\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3])

    caracteristica_classe_1 = "Conjuração (Mago): Inteligência é o seu atributo de conjuração. Você possui um grimório contendo suas magias\n"
    caracteristica_classe_2 = "Recuperação Arcana: Uma vez por dia, durante um descanso curto, você pode recuperar espaços de magia (até metade do seu nível)\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

    # --- 2 Perícias ---
    print("\nMago: Você ganha proficiência em DUAS perícias da lista da sua classe.")
    # Primeira Perícia
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Arcanismo\n2-História\n3-Intuição\n4-Investigação\n5-Medicina\n6-Religião\n"))
        
        if escolha_pericia_1 == 1: pericia_classe_1 = "Arcanismo\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "História\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Investigação\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Medicina\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Arcanismo\n2-História\n3-Intuição\n4-Investigação\n5-Medicina\n6-Religião\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1: pericia_classe_2 = "Arcanismo\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "História\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Investigação\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Medicina\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

    # --- 3 Truques ---
    print("\nMago: Escolha TRÊS truques.")
    # Primeiro Truque
    while True:
        escolha_truque_1 = int(input("Escolha o PRIMEIRO truque:\n1-Ataque Certeiro\n2-Raio de Fogo\n3-Raio de Gelo\n4-Ilusão Menor\n5-Mãos Mágicas\n6-Prestidigitação\n7-Toque Chocante\n"))
        if escolha_truque_1 == 1: truque_classe_1 = "Ataque Certeiro\n"; break
        elif escolha_truque_1 == 2: truque_classe_1 = "Raio de Fogo\n"; break
        elif escolha_truque_1 == 3: truque_classe_1 = "Raio de Gelo\n"; break
        elif escolha_truque_1 == 4: truque_classe_1 = "Ilusão Menor\n"; break
        elif escolha_truque_1 == 5: truque_classe_1 = "Mãos Mágicas\n"; break
        elif escolha_truque_1 == 6: truque_classe_1 = "Prestidigitação\n"; break
        elif escolha_truque_1 == 7: truque_classe_1 = "Toque Chocante\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segundo Truque
    while True:
        escolha_truque_2 = int(input("Escolha o SEGUNDO truque (deve ser diferente do primeiro):\n1-Ataque Certeiro\n2-Raio de Fogo\n3-Raio de Gelo\n4-Ilusão Menor\n5-Mãos Mágicas\n6-Prestidigitação\n7-Toque Chocante\n"))
        if escolha_truque_2 == escolha_truque_1:
            print("\n[ERRO] Truque repetido!")
            continue
        if escolha_truque_2 == 1: truque_classe_2 = "Ataque Certeiro\n"; break
        elif escolha_truque_2 == 2: truque_classe_2 = "Raio de Fogo\n"; break
        elif escolha_truque_2 == 3: truque_classe_2 = "Raio de Gelo\n"; break
        elif escolha_truque_2 == 4: truque_classe_2 = "Ilusão Menor\n"; break
        elif escolha_truque_2 == 5: truque_classe_2 = "Mãos Mágicas\n"; break
        elif escolha_truque_2 == 6: truque_classe_2 = "Prestidigitação\n"; break
        elif escolha_truque_2 == 7: truque_classe_2 = "Toque Chocante\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Terceiro Truque
    while True:
        escolha_truque_3 = int(input("Escolha o TERCEIRO truque (deve ser diferente dos anteriores):\n1-Ataque Certeiro\n2-Raio de Fogo\n3-Raio de Gelo\n4-Ilusão Menor\n5-Mãos Mágicas\n6-Prestidigitação\n7-Toque Chocante\n"))
        if escolha_truque_3 in [escolha_truque_1, escolha_truque_2]:
            print("\n[ERRO] Truque repetido!")
            continue
        if escolha_truque_3 == 1: truque_classe_3 = "Ataque Certeiro\n"; break
        elif escolha_truque_3 == 2: truque_classe_3 = "Raio de Fogo\n"; break
        elif escolha_truque_3 == 3: truque_classe_3 = "Raio de Gelo\n"; break
        elif escolha_truque_3 == 4: truque_classe_3 = "Ilusão Menor\n"; break
        elif escolha_truque_3 == 5: truque_classe_3 = "Mãos Mágicas\n"; break
        elif escolha_truque_3 == 6: truque_classe_3 = "Prestidigitação\n"; break
        elif escolha_truque_3 == 7: truque_classe_3 = "Toque Chocante\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    truques.extend([truque_classe_1, truque_classe_2, truque_classe_3])

    # --- 2 Magias de Nível 1 Preparadas ---
    print("\nMago: Escolha DUAS magias de nível 1 para preparar do seu grimório.")
    # Primeira Magia
    while True:
        escolha_magia_1 = int(input("Escolha a PRIMEIRA magia:\n1-Armadura Arcana\n2-Compreender Idiomas\n3-Detectar Magia\n4-Mísseis Mágicos\n5-Onda Trovejante\n6-Sono\n"))
        
        if escolha_magia_1 == 1: magia_classe_1 = "Armadura Arcana\n"; break
        elif escolha_magia_1 == 2: magia_classe_1 = "Compreender Idiomas\n"; break
        elif escolha_magia_1 == 3: magia_classe_1 = "Detectar Magia\n"; break
        elif escolha_magia_1 == 4: magia_classe_1 = "Mísseis Mágicos\n"; break
        elif escolha_magia_1 == 5: magia_classe_1 = "Onda Trovejante\n"; break
        elif escolha_magia_1 == 6: magia_classe_1 = "Sono\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Segunda Magia
    while True:
        escolha_magia_2 = int(input("Escolha a SEGUNDA magia (deve ser diferente da primeira):\n1-Armadura Arcana\n2-Compreender Idiomas\n3-Detectar Magia\n4-Mísseis Mágicos\n5-Onda Trovejante\n6-Sono\n"))
        
        if escolha_magia_2 == escolha_magia_1:
            print("\n[ERRO] Você já escolheu essa magia! Escolha uma diferente.")
            continue
            
        if escolha_magia_2 == 1: magia_classe_2 = "Armadura Arcana\n"; break
        elif escolha_magia_2 == 2: magia_classe_2 = "Compreender Idiomas\n"; break
        elif escolha_magia_2 == 3: magia_classe_2 = "Detectar Magia\n"; break
        elif escolha_magia_2 == 4: magia_classe_2 = "Mísseis Mágicos\n"; break
        elif escolha_magia_2 == 5: magia_classe_2 = "Onda Trovejante\n"; break
        elif escolha_magia_2 == 6: magia_classe_2 = "Sono\n"; break
        else: print("\n[ERRO] Opção inválida!")

    magias.extend([magia_classe_1, magia_classe_2])

# --- CLASSE: MONGE ---
elif classe == 10:
    tamanho_dado_vida = 8
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Monge não possui magia no nível 1, zerando espaços para evitar erros
    espacos_nivel_1 = 0
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência com armas simples e espadas curtas\n"
    proficiencia_classe_2 = "Proficiência em testes de resistência de Força\n"
    proficiencia_classe_3 = "Proficiência em testes de resistência de Destreza\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3])

    caracteristica_classe_1 = "Defesa sem Armadura: Enquanto não estiver usando armadura nem escudo, sua CA é 10 + modificador de Destreza + modificador de Sabedoria\n"
    caracteristica_classe_2 = "Artes Marciais: Você pode usar Destreza em vez de Força para ataques desarmados, rolar 1d4 de dano, e atacar desarmado como ação bônus\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

    # --- Escolha de Ferramenta ---
    while True:
        escolha_ferramenta = int(input("\nMonge: Escolha UMA proficiência em ferramenta:\n1-Ferramentas de Artesão\n2-Instrumento Musical\n"))
        
        if escolha_ferramenta == 1:
            proficiencias.append("Proficiência com Ferramentas de Artesão\n")
            break
        elif escolha_ferramenta == 2:
            proficiencias.append("Proficiência com Instrumento Musical\n")
            break
        else:
            print("\n[ERRO] Opção inválida!")

    # --- 2 Perícias ---
    print("\nMonge: Você ganha proficiência em DUAS perícias da lista da sua classe.")
    # Primeira Perícia
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Acrobacia\n2-Atletismo\n3-Furtividade\n4-História\n5-Intuição\n6-Religião\n"))
        
        if escolha_pericia_1 == 1: pericia_classe_1 = "Acrobacia\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Atletismo\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "Furtividade\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "História\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Acrobacia\n2-Atletismo\n3-Furtividade\n4-História\n5-Intuição\n6-Religião\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1: pericia_classe_2 = "Acrobacia\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Atletismo\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "Furtividade\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "História\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

# --- CLASSE: PALADINO ---
elif classe == 11:
    tamanho_dado_vida = 10
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Paladino só adquire magias no nível 2, zerando espaços para evitar erros no nível 1
    espacos_nivel_1 = 0
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência em todas as armaduras e escudos\n"
    proficiencia_classe_2 = "Proficiência em armas simples e marciais\n"
    proficiencia_classe_3 = "Proficiência em testes de resistência de Sabedoria\n"
    proficiencia_classe_4 = "Proficiência em testes de resistência de Carisma\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4])

    caracteristica_classe_1 = "Sentido Divino: Como uma ação, você pode detectar a presença de celestiais, corruptores e mortos-vivos, bem como lugares/objetos consagrados ou profanados, a até 18 metros\n"
    caracteristica_classe_2 = "Cura pelas Mãos: Você possui uma reserva de poder curativo igual a 5 vezes seu nível. Como uma ação, você pode tocar uma criatura e curar seus PVs, ou gastar 5 pontos para curar doenças/venenos\n"
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

    # --- 2 Perícias ---
    print("\nPaladino: Você ganha proficiência em DUAS perícias da lista da sua classe.")
    # Primeira Perícia
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Atletismo\n2-Intimidação\n3-Intuição\n4-Medicina\n5-Persuasão\n6-Religião\n"))
        
        if escolha_pericia_1 == 1: pericia_classe_1 = "Atletismo\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Intimidação\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Medicina\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Persuasão\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia (deve ser diferente da primeira):\n1-Atletismo\n2-Intimidação\n3-Intuição\n4-Medicina\n5-Persuasão\n6-Religião\n"))
        
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
            
        if escolha_pericia_2 == 1: pericia_classe_2 = "Atletismo\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Intimidação\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Medicina\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Persuasão\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Religião\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2])

# --- CLASSE: PATRULHEIRO ---
elif classe == 12:
    tamanho_dado_vida = 10
    quantia_dado_por_nivel = 1
    vida_max = vida_max + tamanho_dado_vida
    
    # O Patrulheiro só adquire magias no nível 2, zerando espaços para evitar erros no nível 1
    espacos_nivel_1 = 0
    espacos_nivel_2 = 0
    espacos_nivel_3 = 0
    espacos_nivel_4 = 0
    espacos_nivel_5 = 0

    proficiencia_classe_1 = "Proficiência em armaduras leves e médias\n"
    proficiencia_classe_2 = "Proficiência em escudos\n"
    proficiencia_classe_3 = "Proficiência em armas simples e marciais\n"
    proficiencia_classe_4 = "Proficiência em testes de resistência de Força\n"
    proficiencia_classe_5 = "Proficiência em testes de resistência de Destreza\n"
    proficiencias.extend([proficiencia_classe_1, proficiencia_classe_2, proficiencia_classe_3, proficiencia_classe_4, proficiencia_classe_5])

    # --- Inimigo Predileto ---
    while True:
        escolha_inimigo = int(input("\nPatrulheiro: Escolha seu Inimigo Predileto:\n1-Aberrações\n2-Feras\n3-Dragões\n4-Elementais\n5-Fadas\n6-Corruptores\n7-Mortos-vivos\n"))
        if escolha_inimigo == 1: inimigo = "Aberrações"; break
        elif escolha_inimigo == 2: inimigo = "Feras"; break
        elif escolha_inimigo == 3: inimigo = "Dragões"; break
        elif escolha_inimigo == 4: inimigo = "Elementais"; break
        elif escolha_inimigo == 5: inimigo = "Fadas"; break
        elif escolha_inimigo == 6: inimigo = "Corruptores"; break
        elif escolha_inimigo == 7: inimigo = "Mortos-vivos"; break
        else: print("\n[ERRO] Opção inválida!")
        
    caracteristica_classe_1 = f"Inimigo Predileto ({inimigo}): Você tem vantagem em testes de Sabedoria (Sobrevivência) para rastrear seus inimigos prediletos e testes de Inteligência para lembrar informações sobre eles.\n"

    # --- Explorador Natural ---
    while True:
        escolha_terreno = int(input("\nPatrulheiro: Escolha seu Terreno Predileto:\n1-Ártico\n2-Costa\n3-Deserto\n4-Floresta\n5-Montanha\n6-Pântano\n7-Planície\n8-Subterrâneo\n"))
        if escolha_terreno == 1: terreno = "Ártico"; break
        elif escolha_terreno == 2: terreno = "Costa"; break
        elif escolha_terreno == 3: terreno = "Deserto"; break
        elif escolha_terreno == 4: terreno = "Floresta"; break
        elif escolha_terreno == 5: terreno = "Montanha"; break
        elif escolha_terreno == 6: terreno = "Pântano"; break
        elif escolha_terreno == 7: terreno = "Planície"; break
        elif escolha_terreno == 8: terreno = "Subterrâneo"; break
        else: print("\n[ERRO] Opção inválida!")

    caracteristica_classe_2 = f"Explorador Natural ({terreno}): Quando você faz um teste de Inteligência ou Sabedoria relacionado ao seu terreno predileto, seu bônus de proficiência é dobrado se você for proficiente na perícia.\n"
    
    caracteristicas.extend([caracteristica_classe_1, caracteristica_classe_2])

# --- Idioma do Inimigo Predileto ---
    print("\nPatrulheiro: Você aprende um idioma relacionado ao seu inimigo predileto.")
    while True:
        escolha_idioma = int(input("Escolha o idioma:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Dracônico\n7-Infernal\n8-Celestial\n9-Abissal\n10-Silvestre\n"))
        if escolha_idioma == 1: idiomas.append("Anão\n"); break
        elif escolha_idioma == 2: idiomas.append("Élfico\n"); break
        elif escolha_idioma == 3: idiomas.append("Gigante\n"); break
        elif escolha_idioma == 4: idiomas.append("Goblin\n"); break
        elif escolha_idioma == 5: idiomas.append("Orc\n"); break
        elif escolha_idioma == 6: idiomas.append("Dracônico\n"); break
        elif escolha_idioma == 7: idiomas.append("Infernal\n"); break
        elif escolha_idioma == 8: idiomas.append("Celestial\n"); break
        elif escolha_idioma == 9: idiomas.append("Abissal\n"); break
        elif escolha_idioma == 10: idiomas.append("Silvestre\n"); break
        else: print("\n[ERRO] Opção inválida!")

    # --- 3 Perícias ---
    print("\nPatrulheiro: Você ganha proficiência em TRÊS perícias da lista da sua classe.")
    # Primeira Perícia
    while True:
        escolha_pericia_1 = int(input("Escolha a PRIMEIRA perícia:\n1-Atletismo\n2-Furtividade\n3-Intuição\n4-Investigação\n5-Lidar com Animais\n6-Natureza\n7-Percepção\n8-Sobrevivência\n"))
        if escolha_pericia_1 == 1: pericia_classe_1 = "Atletismo\n"; break
        elif escolha_pericia_1 == 2: pericia_classe_1 = "Furtividade\n"; break
        elif escolha_pericia_1 == 3: pericia_classe_1 = "Intuição\n"; break
        elif escolha_pericia_1 == 4: pericia_classe_1 = "Investigação\n"; break
        elif escolha_pericia_1 == 5: pericia_classe_1 = "Lidar com Animais\n"; break
        elif escolha_pericia_1 == 6: pericia_classe_1 = "Natureza\n"; break
        elif escolha_pericia_1 == 7: pericia_classe_1 = "Percepção\n"; break
        elif escolha_pericia_1 == 8: pericia_classe_1 = "Sobrevivência\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    # Segunda Perícia
    while True:
        escolha_pericia_2 = int(input("Escolha a SEGUNDA perícia:\n1-Atletismo\n2-Furtividade\n3-Intuição\n4-Investigação\n5-Lidar com Animais\n6-Natureza\n7-Percepção\n8-Sobrevivência\n"))
        if escolha_pericia_2 == escolha_pericia_1:
            print("\n[ERRO] Você já escolheu essa perícia! Escolha uma diferente.")
            continue
        if escolha_pericia_2 == 1: pericia_classe_2 = "Atletismo\n"; break
        elif escolha_pericia_2 == 2: pericia_classe_2 = "Furtividade\n"; break
        elif escolha_pericia_2 == 3: pericia_classe_2 = "Intuição\n"; break
        elif escolha_pericia_2 == 4: pericia_classe_2 = "Investigação\n"; break
        elif escolha_pericia_2 == 5: pericia_classe_2 = "Lidar com Animais\n"; break
        elif escolha_pericia_2 == 6: pericia_classe_2 = "Natureza\n"; break
        elif escolha_pericia_2 == 7: pericia_classe_2 = "Percepção\n"; break
        elif escolha_pericia_2 == 8: pericia_classe_2 = "Sobrevivência\n"; break
        else: print("\n[ERRO] Opção inválida!")

    # Terceira Perícia
    while True:
        escolha_pericia_3 = int(input("Escolha a TERCEIRA perícia:\n1-Atletismo\n2-Furtividade\n3-Intuição\n4-Investigação\n5-Lidar com Animais\n6-Natureza\n7-Percepção\n8-Sobrevivência\n"))
        if escolha_pericia_3 in [escolha_pericia_1, escolha_pericia_2]:
            print("\n[ERRO] Perícia repetida! Escolha uma diferente.")
            continue
        if escolha_pericia_3 == 1: pericia_classe_3 = "Atletismo\n"; break
        elif escolha_pericia_3 == 2: pericia_classe_3 = "Furtividade\n"; break
        elif escolha_pericia_3 == 3: pericia_classe_3 = "Intuição\n"; break
        elif escolha_pericia_3 == 4: pericia_classe_3 = "Investigação\n"; break
        elif escolha_pericia_3 == 5: pericia_classe_3 = "Lidar com Animais\n"; break
        elif escolha_pericia_3 == 6: pericia_classe_3 = "Natureza\n"; break
        elif escolha_pericia_3 == 7: pericia_classe_3 = "Percepção\n"; break
        elif escolha_pericia_3 == 8: pericia_classe_3 = "Sobrevivência\n"; break
        else: print("\n[ERRO] Opção inválida!")
            
    pericias.extend([pericia_classe_1, pericia_classe_2, pericia_classe_3])

# ==============================================================================
#                      DISTRIBUIÇÃO DE ATRIBUTOS
# ==============================================================================
print("Usaremos o conjunto padrão de atributos do D&D: 15, 14, 13, 12, 10 e 8.")

forca = 0
destreza = 0
constituicao = 0
inteligencia = 0
sabedoria = 0
carisma = 0

valores_padrao = [15, 14, 13, 12, 10, 8]

for valor in valores_padrao:
    while True:
        # Monta o texto do input dinamicamente usando os \n no seu padrão
        menu_attr = f"\nOnde você quer colocar o valor [{valor}]?\n"
        if forca == 0: menu_attr += "1-Força\n"
        if destreza == 0: menu_attr += "2-Destreza\n"
        if constituicao == 0: menu_attr += "3-Constituição\n"
        if inteligencia == 0: menu_attr += "4-Inteligência\n"
        if sabedoria == 0: menu_attr += "5-Sabedoria\n"
        if carisma == 0: menu_attr += "6-Carisma\n"
        
        escolha_attr = int(input(menu_attr))
        
        if escolha_attr == 1 and forca == 0:
            forca = valor
            print(f"[SUCESSO] Força recebeu {valor}!")
            break
        elif escolha_attr == 2 and destreza == 0:
            destreza = valor
            print(f"[SUCESSO] Destreza recebeu {valor}!")
            break
        elif escolha_attr == 3 and constituicao == 0:
            constituicao = valor
            print(f"[SUCESSO] Constituição recebeu {valor}!")
            break
        elif escolha_attr == 4 and inteligencia == 0:
            inteligencia = valor
            print(f"[SUCESSO] Inteligência recebeu {valor}!")
            break
        elif escolha_attr == 5 and sabedoria == 0:
            sabedoria = valor
            print(f"[SUCESSO] Sabedoria recebeu {valor}!")
            break
        elif escolha_attr == 6 and carisma == 0:
            carisma = valor
            print(f"[SUCESSO] Carisma recebeu {valor}!")
            break
        else:
            print("\n[ERRO] Opção inválida ou atributo já preenchido! Escolha outro número.")

print("\n[SUCESSO] Todos os atributos foram distribuídos!")

# --- ESCOLHA DE ANTECEDENTE ---
while True:
    escolha_antecedente = int(input("Qual o antecedente do seu personagem?\n1-Acólito (Religião)\n2-Artesão de Guilda (Comércio e Ofício)\n3-Artista (Apresentações)\n4-Charlatão (Enganação e Falsificação)\n5-Criminoso (Furtividade e Contrabando)\n6-Eremita (Isolamento e Descobertas)\n7-Forasteiro (Sobrevivência e Ermos)\n8-Herói do Povo (Pessoas comuns, grandes feitos)\n9-Marinheiro (Navegação)\n10-Nobre (Privilégios e Alta Sociedade)\n11-Órfão (Sobrevivência nas Ruas)\n12-Sábio (Estudo e Pesquisa)\n13-Soldado (Disciplina Militar)\n"))

    
    # 1. ACÓLITO
    if escolha_antecedente == 1:
        antecedente = "Acólito"
        pericias.extend(["Intuição (Antecedente)\n", "Religião (Antecedente)\n"])
        caracteristicas.append("Abrigo do Fiel: Você e seus companheiros aventureiros podem receber cura em templos da sua fé.\n")
        ouro = ouro + 15
        print("\nAcólito: Você ganha DOIS idiomas adicionais.")
        
        while True:
            idioma_antecedente_1 = int(input("Escolha o PRIMEIRO idioma:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Dracônico\n7-Infernal\n8-Celestial\n"))
            if idioma_antecedente_1 == 1:  
                if "Anão\n" in idiomas:
                    print("\n[ERRO] Você já possui esse idioma! Escolha outro.")
                    continue
                else:
                    idiomas.append("Anão\n")
                    break
            if idioma_antecedente_1 == 2:
                if "Élfico\n" in idiomas:
                    print("\n[ERRO] Você já possui esse idioma! Escolha outro.")
                    continue
                else:
                    idiomas.append("Anão\n")
                    break
    
            if idioma_antecedente_1 == 3:
                if "Gigante\n" in idiomas:
                    print("\n[ERRO] Você já possui esse idioma! Escolha outro.")
                    continue
                else:
                    idiomas.append("Gigante\n")
                    break

            if idioma_antecedente_1 == 4:
                if "Goblin\n" in idiomas:
                    print("\n[ERRO] Você já possui esse idioma! Escolha outro.")
                    continue
                else:
                    idiomas.append("Goblin\n")
                    break             
            if idioma_antecedente_1 == 5: 
                if "Orc\n" in idiomas:
                    print("\n[ERRO] Você já possui esse idioma! Escolha outro.")
                    continue
                else:
                    idiomas.append("Orc\n")
                    break
            
            if idioma_antecedente_1 == 6: 
                if "Dracônico\n" in idiomas:
                    print("\n[ERRO] Você já possui esse idioma! Escolha outro.")
                    continue
                else:
                    idiomas.append("Dracônico\n")
                    break
            
            if idioma_antecedente_1 == 7: 
                if "Infernal\n" in idiomas:
                    print("\n[ERRO] Você já possui esse idioma! Escolha outro.")
                    continue
                else:
                    idiomas.append("Infernal\n")
                    break
            
            if idioma_antecedente_1 == 8: 
                if "Celestial\n" in idiomas:
                    print("\n[ERRO] Você já possui esse idioma! Escolha outro.")
                    continue
                else:
                    idiomas.append("Celestial\n")
                    break
            
            else: 
                print("\n[ERRO] Opção inválida!")
            
        while True:
            idioma_antecedente_2 = int(input("Escolha o SEGUNDO idioma:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Dracônico\n7-Infernal\n8-Celestial\n"))
            if idioma_antecedente_2 == idioma_antecedente_1: print("\n[ERRO] Idioma repetido!"); continue
            if idioma_antecedente_2 == 1: idiomas.append("Anão\n"); break
            elif idioma_antecedente_2 == 2: idiomas.append("Élfico\n"); break
            elif idioma_antecedente_2 == 3: idiomas.append("Gigante\n"); break
            elif idioma_antecedente_2 == 4: idiomas.append("Goblin\n"); break
            elif idioma_antecedente_2 == 5: idiomas.append("Orc\n"); break
            elif idioma_antecedente_2 == 6: idiomas.append("Dracônico\n"); break
            elif idioma_antecedente_2 == 7: idiomas.append("Infernal\n"); break
            elif idioma_antecedente_2 == 8: idiomas.append("Celestial\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break
        
    # 2. ARTESÃO DE GUILDA
    elif escolha_antecedente == 2:
        antecedente = "Artesão de Guilda"
        pericias.extend(["Intuição (Antecedente)\n", "Persuasão (Antecedente)\n"])
        caracteristicas.append("Membro de Guilda: Membros da sua guilda lhe fornecerão alojamento e comida.\n")
        ouro = ouro + 15
        
        while True:
            ferramenta_antecedente = int(input("\nArtesão: Escolha uma Ferramenta de Artesão:\n1-Ferreiro\n2-Carpinteiro\n3-Cervejeiro\n4-Alquimista\n5-Pedreiro\n"))
            if ferramenta_antecedente == 1: proficiencias.append("Ferramentas de Ferreiro (Antecedente)\n"); break
            elif ferramenta_antecedente == 2: proficiencias.append("Ferramentas de Carpinteiro (Antecedente)\n"); break
            elif ferramenta_antecedente == 3: proficiencias.append("Ferramentas de Cervejeiro (Antecedente)\n"); break
            elif ferramenta_antecedente == 4: proficiencias.append("Suprimentos de Alquimista (Antecedente)\n"); break
            elif ferramenta_antecedente == 5: proficiencias.append("Ferramentas de Pedreiro (Antecedente)\n"); break
            else: print("\n[ERRO] Opção inválida!")
            
        while True:
            idioma_antecedente_1 = int(input("Escolha UM idioma extra:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Dracônico\n"))
            if idioma_antecedente_1 == 1: idiomas.append("Anão\n"); break
            elif idioma_antecedente_1 == 2: idiomas.append("Élfico\n"); break
            elif idioma_antecedente_1 == 3: idiomas.append("Gigante\n"); break
            elif idioma_antecedente_1 == 4: idiomas.append("Goblin\n"); break
            elif idioma_antecedente_1 == 5: idiomas.append("Orc\n"); break
            elif idioma_antecedente_1 == 6: idiomas.append("Dracônico\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break
        
    # 3. ARTISTA
    elif escolha_antecedente == 3:
        antecedente = "Artista"
        pericias.extend(["Acrobacia (Antecedente)\n", "Atuação (Antecedente)\n"])
        proficiencias.append("Kit de Disfarce (Antecedente)\n")
        caracteristicas.append("Por Demanda Popular: Você sempre encontra um lugar para se apresentar em troca de comida.\n")
        ouro = ouro + 15
        
        while True:
            instrumento_antecedente = int(input("\nArtista: Escolha um Instrumento Musical:\n1-Alaúde\n2-Flauta\n3-Lira\n4-Tambor\n5-Trombeta\n"))
            if instrumento_antecedente == 1: proficiencias.append("Alaúde (Antecedente)\n"); break
            elif instrumento_antecedente == 2: proficiencias.append("Flauta (Antecedente)\n"); break
            elif instrumento_antecedente == 3: proficiencias.append("Lira (Antecedente)\n"); break
            elif instrumento_antecedente == 4: proficiencias.append("Tambor (Antecedente)\n"); break
            elif instrumento_antecedente == 5: proficiencias.append("Trombeta (Antecedente)\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break
        
    # 4. CHARLATÃO
    elif escolha_antecedente == 4:
        antecedente = "Charlatão"
        pericias.extend(["Enganação (Antecedente)\n", "Prestidigitação (Antecedente)\n"])
        proficiencias.extend(["Kit de Disfarce (Antecedente)\n", "Kit de Falsificação (Antecedente)\n"])
        caracteristicas.append("Identidade Falsa: Você criou uma segunda identidade com documentação e disfarces.\n")
        ouro = ouro + 15
        break

    # 5. CRIMINOSO
    elif escolha_antecedente == 5:
        antecedente = "Criminoso"
        pericias.extend(["Enganação (Antecedente)\n", "Furtividade (Antecedente)\n"])
        proficiencias.append("Ferramentas de Ladrão (Antecedente)\n")
        caracteristicas.append("Contato Criminal: Você tem um contato confiável em uma rede de criminosos.\n")
        ouro = ouro + 15
        
        while True:
            jogo_antecedente = int(input("\nCriminoso: Escolha um tipo de jogo:\n1-Baralho de Cartas\n2-Dados de Osso\n3-Xadrez do Dragão\n"))
            if jogo_antecedente == 1: proficiencias.append("Baralho de Cartas (Antecedente)\n"); break
            elif jogo_antecedente == 2: proficiencias.append("Dados de Osso (Antecedente)\n"); break
            elif jogo_antecedente == 3: proficiencias.append("Xadrez do Dragão (Antecedente)\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break
        
    # 6. EREMITA
    elif escolha_antecedente == 6:
        antecedente = "Eremita"
        pericias.extend(["Medicina (Antecedente)\n", "Religião (Antecedente)\n"])
        proficiencias.append("Kit de Herborismo (Antecedente)\n")
        caracteristicas.append("Descoberta: O seu isolamento o ajudou a revelar uma descoberta grande e única.\n")
        ouro = ouro + 5
        
        while True:
            idioma_antecedente_1 = int(input("\nEremita: Escolha UM idioma extra:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Celestial\n7-Infernal\n"))
            if idioma_antecedente_1 == 1: idiomas.append("Anão\n"); break
            elif idioma_antecedente_1 == 2: idiomas.append("Élfico\n"); break
            elif idioma_antecedente_1 == 3: idiomas.append("Gigante\n"); break
            elif idioma_antecedente_1 == 4: idiomas.append("Goblin\n"); break
            elif idioma_antecedente_1 == 5: idiomas.append("Orc\n"); break
            elif idioma_antecedente_1 == 6: idiomas.append("Celestial\n"); break
            elif idioma_antecedente_1 == 7: idiomas.append("Infernal\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break

    # 7. FORASTEIRO
    elif escolha_antecedente == 7:
        antecedente = "Forasteiro"
        pericias.extend(["Atletismo (Antecedente)\n", "Sobrevivência (Antecedente)\n"])
        caracteristicas.append("Andarilho: Você tem excelente memória para mapas e pode encontrar comida na natureza.\n")
        ouro = ouro + 10
        
        while True:
            instrumento_antecedente = int(input("\nForasteiro: Escolha um Instrumento Musical:\n1-Alaúde\n2-Flauta\n3-Lira\n4-Tambor\n5-Trombeta\n"))
            if instrumento_antecedente == 1: proficiencias.append("Alaúde (Antecedente)\n"); break
            elif instrumento_antecedente == 2: proficiencias.append("Flauta (Antecedente)\n"); break
            elif instrumento_antecedente == 3: proficiencias.append("Lira (Antecedente)\n"); break
            elif instrumento_antecedente == 4: proficiencias.append("Tambor (Antecedente)\n"); break
            elif instrumento_antecedente == 5: proficiencias.append("Trombeta (Antecedente)\n"); break
            else: print("\n[ERRO] Opção inválida!")
            
        while True:
            idioma_antecedente_1 = int(input("Escolha UM idioma extra:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Silvestre\n"))
            if idioma_antecedente_1 == 1: idiomas.append("Anão\n"); break
            elif idioma_antecedente_1 == 2: idiomas.append("Élfico\n"); break
            elif idioma_antecedente_1 == 3: idiomas.append("Gigante\n"); break
            elif idioma_antecedente_1 == 4: idiomas.append("Goblin\n"); break
            elif idioma_antecedente_1 == 5: idiomas.append("Orc\n"); break
            elif idioma_antecedente_1 == 6: idiomas.append("Silvestre\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break

    # 8. HERÓI DO POVO
    elif escolha_antecedente == 8:
        antecedente = "Herói do Povo"
        pericias.extend(["Lidar com Animais (Antecedente)\n", "Sobrevivência (Antecedente)\n"])
        proficiencias.append("Veículos Terrestres (Antecedente)\n")
        caracteristicas.append("Hospitalidade Rústica: Você pode encontrar um lugar para se esconder entre os plebeus.\n")
        ouro = ouro + 10
        
        while True:
            ferramenta_antecedente = int(input("\nHerói do Povo: Escolha uma Ferramenta de Artesão:\n1-Ferreiro\n2-Carpinteiro\n3-Cervejeiro\n4-Pedreiro\n"))
            if ferramenta_antecedente == 1: proficiencias.append("Ferramentas de Ferreiro (Antecedente)\n"); break
            elif ferramenta_antecedente == 2: proficiencias.append("Ferramentas de Carpinteiro (Antecedente)\n"); break
            elif ferramenta_antecedente == 3: proficiencias.append("Ferramentas de Cervejeiro (Antecedente)\n"); break
            elif ferramenta_antecedente == 4: proficiencias.append("Ferramentas de Pedreiro (Antecedente)\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break

    # 9. MARINHEIRO
    elif escolha_antecedente == 9:
        antecedente = "Marinheiro"
        pericias.extend(["Atletismo (Antecedente)\n", "Percepção (Antecedente)\n"])
        proficiencias.extend(["Ferramentas de Navegador (Antecedente)\n", "Veículos Aquáticos (Antecedente)\n"])
        caracteristicas.append("Passagem de Navio: Você consegue passagem gratuita em navios em troca de serviços.\n")
        ouro = ouro + 10
        break

    # 10. NOBRE
    elif escolha_antecedente == 10:
        antecedente = "Nobre"
        pericias.extend(["História (Antecedente)\n", "Persuasão (Antecedente)\n"])
        caracteristicas.append("Posição de Privilégio: Você é bem-vindo na alta sociedade.\n")
        ouro = ouro + 25
        
        while True:
            jogo_antecedente = int(input("\nNobre: Escolha um tipo de jogo:\n1-Baralho de Cartas\n2-Dados de Osso\n3-Xadrez do Dragão\n"))
            if jogo_antecedente == 1: proficiencias.append("Baralho de Cartas (Antecedente)\n"); break
            elif jogo_antecedente == 2: proficiencias.append("Dados de Osso (Antecedente)\n"); break
            elif jogo_antecedente == 3: proficiencias.append("Xadrez do Dragão (Antecedente)\n"); break
            else: print("\n[ERRO] Opção inválida!")
            
        while True:
            idioma_antecedente_1 = int(input("Escolha UM idioma extra:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Dracônico\n"))
            if idioma_antecedente_1 == 1: idiomas.append("Anão\n"); break
            elif idioma_antecedente_1 == 2: idiomas.append("Élfico\n"); break
            elif idioma_antecedente_1 == 3: idiomas.append("Gigante\n"); break
            elif idioma_antecedente_1 == 4: idiomas.append("Goblin\n"); break
            elif idioma_antecedente_1 == 5: idiomas.append("Orc\n"); break
            elif idioma_antecedente_1 == 6: idiomas.append("Dracônico\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break
        
    # 11. ÓRFÃO
    elif escolha_antecedente == 11:
        antecedente = "Órfão"
        pericias.extend(["Prestidigitação (Antecedente)\n", "Furtividade (Antecedente)\n"])
        proficiencias.extend(["Kit de Disfarce (Antecedente)\n", "Ferramentas de Ladrão (Antecedente)\n"])
        caracteristicas.append("Segredos da Cidade: Você conhece caminhos pela cidade, movendo-se o dobro da velocidade.\n")
        ouro = ouro + 10
        break

    # 12. SÁBIO
    elif escolha_antecedente == 12:
        antecedente = "Sábio"
        pericias.extend(["Arcanismo (Antecedente)\n", "História (Antecedente)\n"])
        caracteristicas.append("Pesquisador: Você geralmente sabe onde e com quem pode obter uma informação.\n")
        ouro = ouro + 10
        print("\nSábio: Você ganha DOIS idiomas adicionais.")
        
        while True:
            idioma_antecedente_1 = int(input("Escolha o PRIMEIRO idioma:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Dracônico\n7-Infernal\n8-Celestial\n"))
            if idioma_antecedente_1 == 1: idiomas.append("Anão\n"); break
            elif idioma_antecedente_1 == 2: idiomas.append("Élfico\n"); break
            elif idioma_antecedente_1 == 3: idiomas.append("Gigante\n"); break
            elif idioma_antecedente_1 == 4: idiomas.append("Goblin\n"); break
            elif idioma_antecedente_1 == 5: idiomas.append("Orc\n"); break
            elif idioma_antecedente_1 == 6: idiomas.append("Dracônico\n"); break
            elif idioma_antecedente_1 == 7: idiomas.append("Infernal\n"); break
            elif idioma_antecedente_1 == 8: idiomas.append("Celestial\n"); break
            else: print("\n[ERRO] Opção inválida!")
            
        while True:
            idioma_antecedente_2 = int(input("Escolha o SEGUNDO idioma:\n1-Anão\n2-Élfico\n3-Gigante\n4-Goblin\n5-Orc\n6-Dracônico\n7-Infernal\n8-Celestial\n"))
            if idioma_antecedente_2 == idioma_antecedente_1: print("\n[ERRO] Idioma repetido!"); continue
            if idioma_antecedente_2 == 1: idiomas.append("Anão\n"); break
            elif idioma_antecedente_2 == 2: idiomas.append("Élfico\n"); break
            elif idioma_antecedente_2 == 3: idiomas.append("Gigante\n"); break
            elif idioma_antecedente_2 == 4: idiomas.append("Goblin\n"); break
            elif idioma_antecedente_2 == 5: idiomas.append("Orc\n"); break
            elif idioma_antecedente_2 == 6: idiomas.append("Dracônico\n"); break
            elif idioma_antecedente_2 == 7: idiomas.append("Infernal\n"); break
            elif idioma_antecedente_2 == 8: idiomas.append("Celestial\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break

    # 13. SOLDADO
    elif escolha_antecedente == 13:
        antecedente = "Soldado"
        pericias.extend(["Atletismo (Antecedente)\n", "Intimidação (Antecedente)\n"])
        proficiencias.append("Veículos Terrestres (Antecedente)\n")
        caracteristicas.append("Patente Militar: Soldados leais reconhecem sua autoridade.\n")
        ouro = ouro + 10
        
        while True:
            jogo_antecedente = int(input("\nSoldado: Escolha um tipo de jogo:\n1-Baralho de Cartas\n2-Dados de Osso\n3-Xadrez do Dragão\n"))
            if jogo_antecedente == 1: proficiencias.append("Baralho de Cartas (Antecedente)\n"); break
            elif jogo_antecedente == 2: proficiencias.append("Dados de Osso (Antecedente)\n"); break
            elif jogo_antecedente == 3: proficiencias.append("Xadrez do Dragão (Antecedente)\n"); break
            else: print("\n[ERRO] Opção inválida!")
        break
        
    else:
        print("\n[ERRO] Opção inválida! Digite um número de 1 a 13.")

# --- BÔNUS DE EQUIPAMENTO INICIAL ---
#ouro = ouro + 100

while True:
    escolha_loja = int(input(f"\n--- SEU OURO: {ouro} PO ---\nO que você deseja acessar?\n1-Armas (Corpo-a-corpo e Distância)\n2-Armaduras e Escudos\n3-Equipamentos de Aventura (Poções, cordas, etc)\n4-Sair da loja e seguir para a Ficha Final\n"))
    
    # --- 1. ARMAS ---
    if escolha_loja == 1:
        while True:
            esc_arma = int(input(f"\n[ARMAS] Ouro atual: {ouro} PO\nEscolha uma arma para comprar:\n1-Adaga (2 PO)\n2-Cajado / Bordão (2 PO)\n3-Espada Curta (10 PO)\n4-Machado de Batalha (10 PO)\n5-Espada Longa (15 PO)\n6-Espada Grande / Montante (50 PO)\n7-Arco Curto (25 PO)\n8-Besta Leve (25 PO)\n9-Arco Longo (50 PO)\n10-Voltar ao menu anterior\n"))
            
            if esc_arma == 1:
                if ouro >= 2:
                    ouro = ouro - 2
                    inventario.append("Adaga\n")
                    print("\n[SUCESSO] Adaga adicionada ao inventário!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 2:
                if ouro >= 2:
                    ouro = ouro - 2
                    inventario.append("Cajado / Bordão\n")
                    print("\n[SUCESSO] Cajado / Bordão adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 3:
                if ouro >= 10:
                    ouro = ouro - 10
                    inventario.append("Espada Curta\n")
                    print("\n[SUCESSO] Espada Curta adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 4:
                if ouro >= 10:
                    ouro = ouro - 10
                    inventario.append("Machado de Batalha\n")
                    print("\n[SUCESSO] Machado de Batalha adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 5:
                if ouro >= 15:
                    ouro = ouro - 15
                    inventario.append("Espada Longa\n")
                    print("\n[SUCESSO] Espada Longa adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 6:
                if ouro >= 50:
                    ouro = ouro - 50
                    inventario.append("Espada Grande / Montante\n")
                    print("\n[SUCESSO] Espada Grande / Montante adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 7:
                if ouro >= 25:
                    ouro = ouro - 25
                    inventario.append("Arco Curto\n")
                    print("\n[SUCESSO] Arco Curto adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 8:
                if ouro >= 25:
                    ouro = ouro - 25
                    inventario.append("Besta Leve\n")
                    print("\n[SUCESSO] Besta Leve adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 9:
                if ouro >= 50:
                    ouro = ouro - 50
                    inventario.append("Arco Longo\n")
                    print("\n[SUCESSO] Arco Longo adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_arma == 10:
                break
            else:
                print("\n[ERRO] Opção inválida!")
                
    # --- 2. ARMADURAS ---
    elif escolha_loja == 2:
        while True:
            esc_armadura = int(input(f"\n[ARMADURAS] Ouro atual: {ouro} PO\nEscolha uma armadura para comprar:\n1-Armadura Acolchoada [Leve] (5 PO)\n2-Armadura de Couro [Leve] (10 PO)\n3-Gibão de Peles [Média] (12 PO)\n4-Camisa de Cota de Malha [Média] (50 PO)\n5-Cota de Anéis [Pesada] (30 PO)\n6-Cota de Malha [Pesada] (75 PO)\n7-Escudo (10 PO)\n8-Voltar ao menu anterior\n"))
            
            if esc_armadura == 1:
                if ouro >= 5:
                    ouro = ouro - 5
                    inventario.append("Armadura Acolchoada\n")
                    print("\n[SUCESSO] Armadura Acolchoada adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_armadura == 2:
                if ouro >= 10:
                    ouro = ouro - 10
                    inventario.append("Armadura de Couro\n")
                    print("\n[SUCESSO] Armadura de Couro adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_armadura == 3:
                if ouro >= 12:
                    ouro = ouro - 12
                    inventario.append("Gibão de Peles\n")
                    print("\n[SUCESSO] Gibão de Peles adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_armadura == 4:
                if ouro >= 50:
                    ouro = ouro - 50
                    inventario.append("Camisa de Cota de Malha\n")
                    print("\n[SUCESSO] Camisa de Cota de Malha adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_armadura == 5:
                if ouro >= 30:
                    ouro = ouro - 30
                    inventario.append("Cota de Anéis\n")
                    print("\n[SUCESSO] Cota de Anéis adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_armadura == 6:
                if ouro >= 75:
                    ouro = ouro - 75
                    inventario.append("Cota de Malha\n")
                    print("\n[SUCESSO] Cota de Malha adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_armadura == 7:
                if ouro >= 10:
                    ouro = ouro - 10
                    inventario.append("Escudo\n")
                    print("\n[SUCESSO] Escudo adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_armadura == 8:
                break
            else:
                print("\n[ERRO] Opção inválida!")
                
    # --- 3. EQUIPAMENTOS GERAIS ---
    elif escolha_loja == 3:
        while True:
            esc_equip = int(input(f"\n[EQUIPAMENTOS DE AVENTURA] Ouro atual: {ouro} PO\nEscolha um equipamento para comprar:\n1-Mochila (2 PO)\n2-Saco de Dormir (1 PO)\n3-Corda de Cânhamo [15m] (1 PO)\n4-Tocha [1 unidade] (1 PO)\n5-Rações [1 dia] (1 PO)\n6-Cantil (2 PO)\n7-Poção de Cura (50 PO)\n8-Foco Arcano / Símbolo Sagrado (5 PO)\n9-Voltar ao menu anterior\n"))
            
            if esc_equip == 1:
                if ouro >= 2:
                    ouro = ouro - 2
                    inventario.append("Mochila\n")
                    print("\n[SUCESSO] Mochila adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_equip == 2:
                if ouro >= 1:
                    ouro = ouro - 1
                    inventario.append("Saco de Dormir\n")
                    print("\n[SUCESSO] Saco de Dormir adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_equip == 3:
                if ouro >= 1:
                    ouro = ouro - 1
                    inventario.append("Corda de Cânhamo (15m)\n")
                    print("\n[SUCESSO] Corda de Cânhamo adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_equip == 4:
                if ouro >= 1:
                    ouro = ouro - 1
                    inventario.append("Tocha\n")
                    print("\n[SUCESSO] Tocha adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_equip == 5:
                if ouro >= 1:
                    ouro = ouro - 1
                    inventario.append("Rações (1 dia)\n")
                    print("\n[SUCESSO] Rações adicionadas!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_equip == 6:
                if ouro >= 2:
                    ouro = ouro - 2
                    inventario.append("Cantil\n")
                    print("\n[SUCESSO] Cantil adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_equip == 7:
                if ouro >= 50:
                    ouro = ouro - 50
                    inventario.append("Poção de Cura\n")
                    print("\n[SUCESSO] Poção de Cura adicionada!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_equip == 8:
                if ouro >= 5:
                    ouro = ouro - 5
                    inventario.append("Foco Arcano / Símbolo Sagrado\n")
                    print("\n[SUCESSO] Foco Arcano / Símbolo Sagrado adicionado!")
                else: print("\n[ERRO] Ouro insuficiente!")
            elif esc_equip == 9:
                break
            else:
                print("\n[ERRO] Opção inválida!")
                
    # --- 4. SAIR DA LOJA ---
    elif escolha_loja == 4:
        print("\nSaindo da loja e empacotando seus itens...")
        break
        
    else:
        print("\n[ERRO] Opção inválida! Escolha de 1 a 4.")

# ==============================================================================
#                      IMPRESSÃO DA FICHA FINAL
# ==============================================================================

print("\n\n" + "="*60)
print("                  FICHA DE PERSONAGEM OFICIAL")
print("="*60)

# Informações Básicas
print(f"NOME: {nome}")
# Caso sua variável de classe seja apenas um número, você pode imprimir apenas a raça e o antecedente, 
# ou garantir que criou uma variável string com o nome da classe escolhida!
print(f"RAÇA: {raca} | CLASSE: {classe} | ANTECEDENTE: {antecedente}")
print(f"PONTOS DE VIDA MÁXIMO: {vida_max}")
print(f"OURO RESTANTE: {ouro} PO")
print("-" * 60)

# Atributos (Ajuste os nomes das variáveis se precisar)
print("\n[ ATRIBUTOS ]")
print(f"FOR: {forca} | DES: {destreza} | CON: {constituicao} | INT: {inteligencia} | SAB: {sabedoria} | CAR: {carisma}")

# Inventário
print("\n[ INVENTÁRIO ]")
if len(inventario) > 0:
    for item in inventario:
        print(f"- {item.strip()}")
else:
    print("- Inventário vazio.")

# Perícias
print("\n[ PERÍCIAS ]")
for pericia in pericias:
    print(f"- {pericia.strip()}")

# Proficiências (Armas, Armaduras, Ferramentas)
print("\n[ PROFICIÊNCIAS ]")
for proficiencia in proficiencias:
    print(f"- {proficiencia.strip()}")

# Idiomas
print("\n[ IDIOMAS ]")
for idioma in idiomas:
    print(f"- {idioma.strip()}")

# Características (Habilidades de Classe e Antecedente)
print("\n[ CARACTERÍSTICAS & HABILIDADES ]")
for caracteristica in caracteristicas:
    print(f"- {caracteristica.strip()}")

# Magias e Truques (Só imprime se o personagem tiver alguma coisa)
if len(truques) > 0 or len(magias) > 0:
    print("\n[ MAGIA ]")
    if espacos_nivel_1 > 0:
        print(f"Espaços de Magia (Nível 1): {espacos_nivel_1}")
        
    if len(truques) > 0:
        print("\nTruques Conhecidos:")
        for truque in truques:
            print(f"  * {truque.strip()}")
            
    if len(magias) > 0:
        print("\nMagias (Nível 1):")
        for magia in magias:
            print(f"  * {magia.strip()}")

print("\n" + "="*60)
print("        PARABÉNS! SEU PERSONAGEM ESTÁ PRONTO PARA A AVENTURA!")
print("="*60 + "\n")

input("\nClique enter para sair...")