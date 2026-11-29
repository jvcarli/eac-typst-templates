# eac-typst-templates

Coleção de templates para apresentações de slides,
relatórios técnicos e laudos do curso de
[Engenharia Acústica](https://www.eac.ufsm.br/)
da [Universidade Federal de Santa Maria](https://www.ufsm.br/),
desenvolvidos em [Typst](https://github.com/typst/typst).

## Estrutura do projeto

```
.
├── examples/
│   ├── complex/            # Exemplo com múltiplos arquivos
│   ├── simple.typ          # Exemplo em arquivo único
│   └── kitchen-sink.typ    # Demonstração completa de todas as funcionalidades
├── scripts/                # Scripts auxiliares para desenvolvimento do projeto
├── src/
│   └── lib.typ             # Código principal do template
├── justfile                # Definição de tasks de desenvolvimento, testes e distribuição
├── pixi.toml               # Configuração do Pixi
└── typst.toml              # Arquivo de manifesto com metadados do pacote
```

## Instalação

### Typst Universe

O pacote ainda não está disponível no [Typst Universe](https://typst.app/universe/).
Por enquanto, use a [instalação local](#local).

### Local

Para usar o pacote em outros projetos, instale-o localmente.
Dentro do ambiente de desenvolvimento (veja [contribuindo](#contribuindo)), rode:

```shell
just install
```

O pacote é instalado em:

- Windows: `%APPDATA%\typst\packages\local\eac-typst-templates\<versão>\`
- Linux: `~/.local/share/typst/packages/local/eac-typst-templates/<versão>/`
- macOS: `~/Library/Application Support/typst/packages/local/eac-typst-templates/<versão>/`

sendo `<versão>` a versão definida no `typst.toml`.

Para importar o pacote, use o _namespace_ `@local` e a versão instalada.
Por exemplo, para a versão `0.1.0`:

```typst
#import "@local/eac-typst-templates:0.1.0": templates
```

> [!NOTE]
> Alterações feitas no repositório não são refletidas automaticamente no pacote instalado.
> Após modificar o pacote, rode `just install` novamente para atualizá-lo.
> Para removê-lo, rode `just uninstall`.
> Apenas a versão declarada no `typst.toml` é removida; as demais, caso existam, são mantidas.

> [!NOTE]
> Se você definiu a variável `TYPST_PACKAGE_PATH`, o pacote é instalado em
> `$TYPST_PACKAGE_PATH/local/eac-typst-templates/<versão>/`.

## Contribuindo

Contribuições são bem-vindas!
Isso inclui [reportar _bugs_ ou sugerir melhorias](https://github.com/jvcarli/eac-typst-templates/issues/new),
melhorar a documentação ou abrir um _pull request_ com modificações no código.

Este projeto usa o gerenciador de pacotes [Pixi](https://pixi.prefix.dev/latest/) para gerir as
dependências de desenvolvimento.

**Pré-requisitos de desenvolvimento:**
- [Git](https://git-scm.com/)
- [Pixi](https://pixi.prefix.dev/latest/)

Com ambos instalados abra a shell de sua preferência e rode os comandos:

```shell
git clone https://github.com/jvcarli/eac-typst-templates
cd eac-typst-templates
pixi shell
just setup
```

> [!NOTE]
> `pixi shell` instalará todas as dependências de desenvolvimento necessárias
> e o colocará em um ambiente de desenvolvimento com elas disponíveis.

> [!NOTE]
> O uso do [Just](https://github.com/casey/just) não é obrigatório.
> Ele é um _command runner_ utilizado para facilitar tarefas comuns de desenvolvimento.
> Caso prefira, é possível executar os comandos manualmente,
> basta consultar o arquivo [`justfile`](./justfile) para ver o que cada receita faz.
> O Just será instalado ao executar `pixi shell`.
> Você pode ver todas as receitas disponíveis digitando `just` ou `just --list`.

Abra o projeto no seu editor de preferência e modifique o que desejar.
Consulte os códigos da pasta examples/ para ver exemplos de utilização da biblioteca.
O arquivo examples/kitchen-sink.typ contém um exemplo de uso de todas as funcionalidades deste pacote.

## Licença

[MIT](./LICENSE.md)
