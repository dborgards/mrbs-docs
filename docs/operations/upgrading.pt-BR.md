# Atualizando

Planeje uma atualização MRBS como uma alteração no aplicativo e no banco de dados.

## Antes da atualização

1. Leia as notas de lançamento de cada versão que está sendo cruzada.
2. Faça backup do banco de dados e verifique se ele pode ser restaurado.
3. Faça backup de `config.inc.php`, temas personalizados, arquivos de perguntas frequentes do site e outras alterações locais.
4. Registre o PHP atual, banco de dados, autenticação e configuração de correio.
5. Agende uma janela de manutenção para sistemas de produção.

!!! warning

    Não substitua a instalação e presuma que as alterações locais sobreviverão. Compare sua configuração com a nova amostra e reaplique substituições intencionais.

## Substitua os arquivos do aplicativo

Instale uma cópia limpa da nova versão. Transporte arquivos específicos do site, não arquivos de aplicativos antigos.

Em particular:

- comece com o novo `config.inc.php-sample`;
- transferir os valores necessários do antigo `config.inc.php`;
- reaplicar temas personalizados e conteúdo de perguntas frequentes deliberadamente; e
- não substitua novos arquivos padrão por cópias antigas.

## Atualização de banco de dados

MRBS atualiza esquemas históricos suportados automaticamente quando o aplicativo é executado pela primeira vez. Pode solicitar credenciais de banco de dados com direitos para alterar tabelas.

Use uma conta de atualização dedicada se a conta de tempo de execução normal não puder alterar o esquema.

## Verificação

Após a atualização, teste:

- login e logout;
- acesso de administrador;
- visualizações de dia, semana e mês;
- criar, editar e excluir;
- reservas recorrentes;
- aprovação e registro quando habilitado;
- pesquisa, relatórios e exportação;
- entrega de e-mail; e
- caminhos de plano de fundo ou de integração, como LDAP, SAML ou login CMS.

Verifique a página do administrador **Help** para obter o MRBS esperado e as versões do esquema.

## Reverter

Uma reversão requer os arquivos anteriores do aplicativo e um backup de banco de dados compatível. Restaurar apenas os arquivos pode deixar o aplicativo antigo conectado a um esquema mais recente.