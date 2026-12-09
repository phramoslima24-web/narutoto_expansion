# Como testar (no jogo, após compilar)

Use um mundo de criativo com cheats. Instale Narutoto 0.4.1 + dependências + este add-on.
Para pular a escolha de ninja do Narutoto, defina `requireNinja = false` em `config/narutoto_expansion-common.toml`
(ou escolha o caminho ninja no Narutoto e verifique que há chakra).

## Etapa 1/2: carga e integração
1. O jogo abre sem erro e o log mostra o mod `narutoto_expansion`. Aba criativa "Narutoto Expansion" com Selo e 8 ovos.
2. `/bijuu info` -> "não é hospedeiro". Sem crash ao relogar.
3. Sem Narutoto o jogo deve recusar carregar (dependência obrigatória).

## Etapa 3: Bijū e Jinchūriki
1. `/bijuu spawn shukaku 20` gera a Shukaku com 20% de vida: não ataca, solta fumaça. Faça o mesmo com as 8 (`/bijuu spawn <nome>`).
2. Selo de Bijū (crie com papel + saco de tinta + redstone, ou pegue na aba) com clique direito na Bijū fraca -> mensagem global de selamento, a Bijū some.
3. Repita com a Bijū cheia: mensagem "ainda forte demais". Com outro jogador: Bijū já tomada.
4. `/bijuu info` mostra Bijū, maestria, formas liberadas. Pressione **H**: forma 1 liga (partículas coloridas, mais vida/dano); H de novo desliga.
5. `/bijuu mastery @s shukaku 700` -> mensagem "nova forma desbloqueada"; **Shift+H** troca o nível; H liga o nível escolhido.
6. Observe a barra de chakra do Narutoto cair ao ligar, e a barra da Bijū cair por segundo no HUD (canto inferior esquerdo).
7. Traços: Matatabi (atacante pega fogo), Isobu (respira na água), Saiken (atacante envenenado), Shukaku (flechas causam metade).
8. Morra em forma: Bijū reaparece fraca, `/bijuu info` mostra sem hospedeiro, a maestria permanece. `/bijuu host @s <bijū>` testa o fluxo admin.
9. Relogue e reinicie o servidor: hospedeiro e maestria persistem; a forma volta desligada, sem bônus de atributo preso.

## Etapa 4: modos e Bijūdama
1. **G** alterna Suprimido -> Sincronia -> Fúria (Fúria só com forma ativa). Em Sincronia o chakra do Narutoto sobe e a reserva da Bijū desce.
2. Em forma 2+, segure **B**: esfera de partículas cresce, você fica lento. Solte: a Bijūdama sai. Abra um menu segurando B: deve cancelar/soltar sem travar.
3. Crateras respeitam `/gamerule mobGriefing false` e `terrainDamage = false`. Você não toma dano da própria bomba.
4. Recarga e custo: barra cinza do HUD e mensagem de recarga; sem chakra a bomba não sai.
5. Bijū selvagem agressiva (`aggressive = true`) ataca de longe com Bijūdama após uma espera visível.
6. Em servidor dedicado: mesmos testes; verifique que a HUD atualiza (sincronização) e que não há erro no log.

Se algo falhar, envie `logs/latest.log` (ou `crash-reports`) para correção.
