# Arquitetura e arquivos (Etapas 1 a 4)

## Decisões de integração (verificadas no código do Narutoto 0.4.1)
- O Narutoto guarda chakra, nível e `ninja` na capability `NarutotoModVariables.PLAYER_VARIABLES_CAPABILITY`.
  O add-on **lê e escreve** `chakra` (sempre seguido de `syncPlayerVariables`) e **lê** `chakra_maximum`, `ninja` e `jinchuriki`.
- O campo `jinchuriki` do Narutoto só significa "hospedeiro da Kurama" (`== 9.0`). O add-on **nunca grava 1 a 8 nele**:
  usa capability própria (`ExpansionData`). Isso evita acionar a lógica da Kurama.
- **Kurama não é reimplementada** (evita sistema duplicado): `BeastType.KURAMA` é "externa". Quem é hospedeiro da Kurama
  não pode hospedar outra Bijū (`NarutotoBridge.isNineTailsHost`). Formas e bomba da Kurama continuam as do Narutoto.
- Custos em chakra são **frações de `chakra_maximum`**, então funcionam em qualquer escala do Narutoto.
- Respeita o efeito `NO_CHARKRA` do Narutoto.
- Toda referência a classes do Narutoto fica em **`integration/NarutotoBridge.java`**, protegida contra `LinkageError`.

## Etapa 1: estrutura (criados)
| Arquivo | Função |
|---|---|
| `build.gradle`, `settings.gradle`, `gradle.properties` | Projeto ForgeGradle 6 / MC 1.20.1 / Forge 47.3.0 / Java 17; Narutoto via `libs/` |
| `META-INF/mods.toml`, `pack.mcmeta` | Metadados; dependência obrigatória de `narutoto` `[0.4.1,0.4.2)` |
| `NarutotoExpansion.java` | Entrada do mod, registros, config, canal de rede |
| `config/ExpansionConfig.java` | Toda a configuração (ver `config/narutoto_expansion-common.toml`) |
| `data/BeastType.java` | As 9 Bijū (dados: cor, poder, dificuldade, tamanho) |
| `data/ChakraMode.java`, `data/FormRules.java` | Modos de chakra e regras das 4 formas |
| `data/ExpansionData.java`, `data/ExpansionCapability.java` | Estado do jogador, persistência NBT, clone |
| `data/BeastRegistryData.java` | Um hospedeiro por Bijū no mundo (SavedData) |

## Etapa 2: integração e rede (criados)
| Arquivo | Função |
|---|---|
| `integration/NarutotoBridge.java` | Único ponto de contato com o Narutoto |
| `network/ExpansionNetwork.java` | Canal próprio: ações cliente->servidor, sincronização servidor->cliente |
| `client/ClientSync.java` | Aplica a sincronização no cliente |
| `event/PlayerEvents.java` | Tick, login/respawn, passivas por Bijū, morte do hospedeiro, maestria por abates |

## Etapa 3: Bijū, Jinchūriki e transformações (criados)
| Arquivo | Função |
|---|---|
| `content/entity/TailedBeastEntity.java`, `ModEntities.java` | 8 Bijū selvagens; enfraquecem a 25% de vida; atacam com Bijūdama à distância |
| `content/item/SealingTagItem.java`, `ModItems.java`, `ModCreativeTabs.java` | Selo de Bijū, 8 ovos geradores, aba criativa |
| `core/BijuuService.java` | Tornar-se hospedeiro, liberar, gerar Bijū |
| `core/FormService.java` | 4 formas, bônus de atributos, traços, reserva de chakra da Bijū, maestria, modos |
| `command/BijuuCommand.java` | `/bijuu info|host|release|mastery|form|free|spawn` |
| `client/BeastModel.java`, `BeastRenderer.java` | Modelo **placeholder** em Java (uma cauda por cauda da Bijū) |

## Etapa 4: modos de chakra e Bijūdama (criados)
| Arquivo | Função |
|---|---|
| `core/BombService.java` | Carregar (segurar) e lançar a Bijūdama do jogador |
| `content/entity/BijuudamaEntity.java` | Projétil: explosão sem dano ao dono, respeita `mobGriefing`, efeito por Bijū |
| `client/BijuudamaRenderer.java`, `HudOverlay.java`, `ClientSetup.java` | Visual, HUD e teclas (H, G, B) |
| `assets/.../lang/*.json`, `models/item/*`, `textures/*`, `recipes/sealing_tag.json` | Recursos (en_us, pt_br; texturas placeholder) |
| `tools/generate_placeholders.py` | Gera as texturas placeholder |

## Mecânicas implementadas
- **Selamento:** Bijū com vida <= 25% + Selo de Bijū (clique direito) torna o jogador Jinchūriki. Uma Bijū por jogador, um hospedeiro por Bijū.
- **Formas 1 a 4:** liberadas por maestria (`{0,0,120,320,650} x dificuldade da Bijū`). Dão dano, velocidade, vida, armadura e resistência a empurrão.
  Custo de ativação em chakra do Narutoto; manutenção em chakra da Bijū por segundo.
- **Traços por Bijū** (em forma): Shukaku -50% dano de projétil; Matatabi resistência a fogo e incendeia atacantes; Isobu respirar na água e graça do golfinho;
  Son Gokū resistência a fogo e força; Kokuō velocidade; Saiken envenena atacantes; Chōmei queda lenta e salto; Gyūki resistência.
- **Modos:** Suprimido, Sincronia (converte chakra da Bijū em chakra do Narutoto e treina maestria), Fúria (mais dano, menos armadura, custo e maestria dobrados).
- **Bijūdama:** exige forma >= 2 (configurável), segurar B para carregar, soltar para lançar; raio cresce com carga, poder da Bijū e maestria; efeito extra (Shukaku cegueira, Saiken veneno, Isobu lentidão; Matatabi e Son Gokū incendeiam).
- **Progressão:** maestria por Bijū (sobrevive à morte), por tempo em forma, em Sincronia, por abates e por lançar Bijūdama.
- Ao morrer, o hospedeiro libera a Bijū (reaparece enfraquecida), configurável.

## Limitações conhecidas
- Não compilado nem testado no jogo (ver README).
- Visuais são placeholders: sem animações próprias nem modelo da Forma 4 (Avatar) além do bônus de atributos.
- Sem geração natural das Bijū: use ovos, `/bijuu spawn` ou crie um mecanismo depois.
- Kurama continua 100% do Narutoto.
- Jūbi, jutsus novos, genjutsu, taijutsu, kekkei genkai, dōjutsus e clãs são as etapas 5 em diante (não feitas).
