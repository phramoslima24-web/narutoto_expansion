# Narutoto Expansion (add-on para Narutoto 0.4.1)

Minecraft **1.20.1**, Forge **47.x**, Java **17**. Mod ID: `narutoto_expansion`.
Requer o **Narutoto 0.4.1** (obrigatório). Não modifica o JAR do Narutoto e não usa APIs do NeoForge.

**Estado:** a API usada pelo add-on foi conferida no JAR 0.4.1 enviado. O build completo contra Forge e o teste dentro do jogo ainda precisam ser executados no GitHub Actions/ambiente Minecraft.

## Como compilar
1. O JAR enviado já está incluído em `libs/narutoto-0.4.1.jar`. Mantenha esse arquivo na pasta `libs/`.
2. Gere o wrapper: `gradle wrapper --gradle-version 8.1.1` (precisa de Gradle instalado) ou abra a pasta no IntelliJ/Eclipse.
3. `./gradlew build` -> o JAR sai em `build/libs/narutoto_expansion-0.1.0.jar`.
4. Para testar: `./gradlew runClient`. Coloque em `run/mods/` o `narutoto-0.4.1.jar` e as dependências do Narutoto
   (GeckoLib, PlayerAnimator, Photon/LDLib, Pehkui, conforme o `mods.toml` dele). Em produção, ponha o JAR do
   add-on e o do Narutoto (com as dependências dele) na pasta `mods` do Minecraft 1.20.1 com Forge 47.
5. Texturas placeholder: `pip install pillow && python3 tools/generate_placeholders.py` (já geradas).

## Licenças
- Todo o código e assets deste projeto são originais ou placeholders gerados por script. Nada foi copiado do Ninshu Origins
  (All Rights Reserved) nem do Naruto Destination (All Rights Reserved); ambos serviram só para estudar arquitetura.
- O JAR original do Narutoto 0.4.1 foi incluído sem modificações porque foi fornecido para este projeto. Confira os termos de licença do mod antes de redistribuir o pacote publicamente.
- Defina a licença e o autor reais em `gradle.properties` (`mod_license`, `mod_authors`).

Para o workflow do GitHub Actions funcionar, mantenha `libs/narutoto-0.4.1.jar` commitado no repositório. Não é necessário configurar `NARUTOTO_JAR_BASE64` em Secrets.

Documentação: `docs/ARCHITECTURE.md` (arquivos e arquitetura) e `docs/TESTING.md` (como testar).
