# Aviso importante para a versão 44: novo addon RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

A versão 44 inclui um addon opcional que liga o PlayStation-X ao RetroAchievements para mostrar os seus pontos, classificação global e número de contactos. **O addon tem de ser instalado separadamente no Batocera.** Não foi testado em versões do Batocera anteriores à 43.

### Como instalar

1. Antes de instalar, ative o RetroAchievements no Batocera e inicie sessão na sua conta.
2. Edite `retroachievements-addons/api-ra.json` do tema e introduza a Web API Key da conta RetroAchievements ativa no Batocera, disponível no [painel de controlo do RetroAchievements](https://retroachievements.org/settings?tab=applications). Introduza a chave entre as aspas. Guarde o ficheiro.
3. Ligue-se ao Batocera por SSH.
4. Execute o seguinte comando. O exemplo usa o nome da pasta do ZIP do GitHub; altere-o se a pasta do tema tiver outro nome.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. Se a instalação for bem-sucedida, a lista de jogos será recarregada automaticamente e aparecerão os seus pontos RetroAchievements e as novas opções.

### Como funciona

Por predefinição, Ao sair de um jogo, o addon verifica alterações e atualiza o tema automaticamente. Se a recarga automática falhar, use **Atualizar listas de jogos** para mostrar os dados guardados. A última atualização automática fica registada em `share/system/playstation-x-ra-addon/last-refresh.log`. Em algumas ocasiões, os dados podem não ser atualizados imediatamente e demorar alguns minutos, dependendo da ligação à rede e da carga da API do RetroAchievements.

### Novas opções do tema para RetroAchievements

Após a instalação, estas opções ficam disponíveis nas definições do tema:

- **Mostrar pontos RetroAchievements:** Escolha Hardcore (estrela dourada), Casual / Softcore (estrela prateada) ou Não. Os pontos aparecem junto à estrela nas áreas superiores normal e limpa. No esquema normal, os pontos substituem o ano (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Pontos softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Pontos hardcore</td></tr></table>

- **Mostrar classificação RetroAchievements:** Escolha Sim ou Não. Quando ativada e disponível, a classificação alterna com a estrela e os pontos através de uma animação na mesma área.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Classificação</td></tr></table>

- **Mostrar contactos RetroAchievements:** Escolha Não, A seguir, Seguidores ou Mútuos (contas que se seguem mutuamente). No esquema normal, o número substitui a versão (v.44); no limpo, aparece sobre o ponto azul junto ao avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Queres mais um amigo no RetroAchievements? Segue [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Atualização do RetroAchievements:** Escolha **Recarga automática** (predefinição) ou **Apenas aviso**. Com apenas aviso, o addon guarda os novos dados e pede que atualize a lista de jogos manualmente; poderá ser necessário fazê-lo duas vezes.

Quando existem dados do addon disponíveis, o ecrã de carregamento mostra o logótipo do RetroAchievements e **ready** junto à versão do tema.

### Mudar de conta RetroAchievements

Inicie sessão com a nova conta RetroAchievements no Batocera. Os dados da conta anterior deixarão de aparecer no tema. Para ver os dados da nova conta, substitua a chave Web API em `retroachievements-addons/api-ra.json` pela da nova conta e execute novamente o comando de instalação por SSH.

