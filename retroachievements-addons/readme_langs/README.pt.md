# Aviso importante para a versão 44: novo addon RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

A versão 44 inclui um addon opcional que liga o PlayStation-X ao RetroAchievements para mostrar os seus pontos, classificação global e número de contactos. **O addon tem de ser instalado separadamente no Batocera.** Não foi testado em versões do Batocera anteriores à 43.

### Como instalar

1. Antes de instalar, ative o RetroAchievements no Batocera e inicie sessão na sua conta.
2. Edite `retroachievements-addons/api-ra.json` do tema e introduza a Web API Key da conta RetroAchievements ativa no Batocera, disponível no [painel de controlo do RetroAchievements](https://retroachievements.org/settings?tab=applications). Introduza a chave entre as aspas. Guarde o ficheiro.
3. Ligue-se ao Batocera por SSH.
4. Execute o seguinte comando. Altere o nome da pasta no caminho se a pasta do tema tiver outro nome. O comando instala o complemento e importa o progresso dos jogos RetroAchievements que já jogou.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. Se a instalação for bem-sucedida, a lista de jogos será recarregada automaticamente e aparecerão os seus pontos RetroAchievements e as novas opções.

### Como funciona

Por predefinição, Ao sair de um jogo, o addon verifica alterações e atualiza o tema automaticamente. Se a recarga automática falhar, use **Atualizar listas de jogos** para mostrar os dados guardados. A última atualização automática fica registada em `share/system/playstation-x-ra-addon/last-refresh.log`. Em algumas ocasiões, os dados podem não ser atualizados imediatamente e demorar alguns minutos, dependendo da ligação à rede e da carga da API do RetroAchievements.

Após uma atualização do tema que altere os dados importados, o complemento importa o progresso uma única vez ao iniciar. Não é necessário executar comandos SSH novamente; o estado é registado por conta e, se falhar, tenta de novo no arranque seguinte. Se a recarga automática falhar, utiliza **Atualizar listas de jogos**.

### Novas opções do tema para RetroAchievements

Após a instalação, estas opções ficam disponíveis nas definições do tema:

- **Mostrar pontos RetroAchievements:** Escolha Hardcore (estrela dourada), Casual / Softcore (estrela prateada) ou Não. Os pontos aparecem junto à estrela nas áreas superiores normal e limpa. No esquema normal, os pontos substituem o ano (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Pontos softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Pontos hardcore</td></tr></table>

- **Mostrar classificação RetroAchievements:** Escolha Sim ou Não. Quando ativada e disponível, a classificação alterna com a estrela e os pontos através de uma animação na mesma área.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Classificação</td></tr></table>

- **Mostrar contactos RetroAchievements:** Escolha Não, A seguir, Seguidores ou Mútuos (contas que se seguem mutuamente). No esquema normal, o número substitui a versão (v.44); no limpo, aparece sobre o ponto azul junto ao avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Queres mais um amigo no RetroAchievements? Segue [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Atualização do RetroAchievements:** Escolha **Recarga automática** (predefinição) ou **Apenas aviso**. Com apenas aviso, o addon guarda as alterações e pede que recarregue a lista uma única vez quando quiser.

Quando existem dados do addon disponíveis, o ecrã de carregamento mostra o logótipo do RetroAchievements e **ready** junto à versão do tema.

### Conquistas, troféus e coroas (versão 44.1 do tema)

- **Contador de conquistas:** O cartão ativo dos carrosséis PS4 e PS5 Classic mostra conquistas obtidas/total (por exemplo, `21/32` ou `0/32`) depois de iniciar o jogo com RetroAchievements pelo menos uma vez. **Mostrar troféus dentro do carrossel PS4 / PS5** está ativado por predefinição e pode ser desativado nas opções.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Contador de conquistas no cartão ativo PS4 e PS5" width="720">

- **Linha de informação:** Mostra troféus obtidos/total, incluindo `0/N`; selecionar o ícone abre o RetroAchievements. O ecrã de carregamento também mostra o contador e, se existir, a coroa antes do troféu.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Linha de informação com coroa e contador de troféus" width="324">

- **Estados da coroa:** contorno cinzento = concluído em Softcore; preenchida cinzenta = concluído em Hardcore; contorno dourado = todas as conquistas em Softcore; preenchida dourada = todas as conquistas em Hardcore.

  | Estado | Significado |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Concluído (Softcore) | Jogo concluído em modo Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Concluído (Hardcore) | Jogo concluído em modo Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Completo | Todas as conquistas obtidas em Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Dominado | Todas as conquistas obtidas em Hardcore. |

As coroas podem aparecer nos cartões, na linha de informação e no ecrã de carregamento quando existem dados disponíveis.

### Atividade recente do RetroAchievements

O ticker de sistemas e coleções pode mostrar:

- **Última conquista:** troféu, progresso obtido/total e jogo da conquista mais recente.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Ticker da última conquista" width="567">

- **Última coroa:** jogo que obteve mais recentemente uma coroa e o respetivo nível.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Ticker da última coroa" width="510">

- **Perto de concluir:** jogo instalado ao qual faltem três conquistas Hardcore ou menos.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Ticker Perto de concluir" width="567">


### Mudar de conta RetroAchievements

Inicie sessão com a nova conta RetroAchievements no Batocera. Os dados da conta anterior deixarão de aparecer no tema. Para ver os dados da nova conta, substitua a chave Web API em `retroachievements-addons/api-ra.json` pela da nova conta e execute novamente o comando de instalação por SSH.

