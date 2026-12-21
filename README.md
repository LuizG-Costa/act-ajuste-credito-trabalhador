# 🛠️ Normalizador JSON — Crédito ao Trabalhador

> *Versão de portfólio anonimizada (sem ativos visuais proprietários).*

Ferramenta desktop em **Python** com interface gráfica (**Tkinter**) desenvolvida para abrir, validar, pré-visualizar alterações e corrigir automaticamente arquivos **JSON** de operações de Crédito ao Trabalhador antes de submissão ou integração.

---

## 🎯 Problema que Resolve

Arquivos JSON gerados por sistemas ou planilhas frequentemente perdem **zeros à esquerda** em identificadores numéricos (como número de contrato e código de instituição financeira), causando rejeições em integrações. Esta ferramenta identifica exatamente quais registros estão fora do padrão e aplica a normalização com segurança.

---

## ✨ Funcionalidades

- **Leitura e formatação de JSON:** abre arquivos `.json` com validação sintática e exibição formatada no editor integrado.
- **Regras automáticas de padronização:**
  - `contrato`: preenchimento com zeros à esquerda até **15 dígitos** (`zfill(15)`).
  - `ifConcessora.codigo`: preenchimento com zeros à esquerda até **3 dígitos** (`zfill(3)`).
- **Prévia comparativa antes de aplicar:** popup com tabela (`Treeview`) exibindo **Item Nº**, **Campo**, **Valor Anterior** e **Valor Corrigido** antes de confirmar a alteração.
- **Exportação segura:** valida novamente o JSON antes de gravar o arquivo corrigido (`Correção_<nome>.json`).

---

## 🛠️ Tecnologias

- **Linguagem:** Python 3.10+
- **Interface Gráfica:** `tkinter` / `ttk` (biblioteca padrão do Python)
- **Manipulação de Dados:** `json`

---

## 🚀 Como Executar

Não exige dependências externas além do Python 3 com Tkinter:

```bash
git clone https://github.com/LuizG-Costa/json-credit-normalizer.git
cd json-credit-normalizer
python normalizador_json.py
```

---

## 👤 Autor

**Luiz Gustavo Costa Freitas**  
Desenvolvedor Back-end & Analista de Dados  
[LinkedIn](https://www.linkedin.com/in/luizg-costaf/) · [GitHub](https://github.com/LuizG-Costa)
