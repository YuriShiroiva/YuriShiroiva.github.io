# Integração dos resultados do Home Credit

O site entrega `results.json` com a versão do esquema. Quando o arquivo contém apenas `schemaVersion`, a página exibe os estados pendentes nos dois idiomas. Todo o conteúdo estático e a demonstração de perda esperada também funcionam sem evidência empírica publicada.

## Reproduzir e importar

1. Importe os notebooks no Kaggle e anexe os dados de Home Credit Default Risk. Use `FAST_MODE` para testar o fluxo e depois execute o protocolo completo.
2. Salve as saídas de cada notebook em uma pasta privada diferente. A V4 e a V5 reexecutam etapas anteriores e podem sobrescrever arquivos com o mesmo nome se forem exportadas para a mesma pasta.
3. Registre a versão da execução do Kaggle, o commit do notebook, o modo e as versões das bibliotecas. Confira amostra, seed e métricas contra os logs antes de publicar. O identificador passado ao importador aparece na página.
4. Rode na raiz do portfólio, em um ambiente Python com NumPy, Pandas e scikit-learn:

   ```powershell
   python tools/import_home_credit_results.py --v1 CAMINHO_V1 ID_V1 fast --v2 CAMINHO_V2 ID_V2 unknown --v3 CAMINHO_V3 ID_V3 full --v4 CAMINHO_V4 ID_V4 full
   ```

   Quando a V5 estiver disponível, acrescente `--v5 CAMINHO_V5 ID_V5 full --segment-feature APP_AGE_YEARS`. Use `AMT_CREDIT` se esse for o valor de `segment_feature` no log da V5. O modo é `full`, `fast` ou `unknown` quando o CSV não permite confirmá-lo. Cada execução do comando recompõe o manifesto com as versões fornecidas. Para revisão local antes de substituir o manifesto, use `--output CAMINHO.json`.

5. Revise `results.json` e os gráficos em `python -m http.server 4321`. Abra `/projetos/home-credit.html` e `/en/projects/home-credit.html`. Inclua no Git somente o manifesto agregado e as imagens autorizadas.

## Contrato por versão

| Versão | Entradas usadas | Evidência exibida |
|---|---|---|
| V1 | `v1_cv_metrics.csv` | ROC-AUC e Average Precision por fold no card da V1. |
| V2 | `experimentos_v2.csv` | ROC-AUC OOF e número de atributos para as duas configurações no card da V2. |
| V3 | `v3_holdout_predictions.csv` com `TARGET_real` e os cinco scores | ROC-AUC, Average Precision, Brier Score, curvas ROC e PR e prevalência. Compare com `v3_model_comparison.csv`. |
| V4 | `v4_holdout_calibrated_predictions.csv`, `v4_threshold_development.csv`, `v4_threshold_holdout.csv`, `v4_shap_feature_importance.csv` | Confiabilidade por decis de probabilidade, Brier e Log Loss do blend bruto e calibrado, importância SHAP do LightGBM separado e análise de limiares. Compare com `v4_calibration_holdout_metrics.csv`. |
| V5 | `v5_psi_features.csv`, `v5_segments.csv`, `v5_bootstrap_ci.csv`, `v5_model_monitoring_report.json`, `v5_data_quality.csv` | PSI de scores e variáveis, métricas por segmento, intervalos bootstrap de 95% de ROC-AUC e Brier, contagem de divergências de tipo e lista das maiores variações de nulos. |

As métricas da V3 são calculadas sobre todas as linhas do mesmo arquivo de holdout. As curvas são reduzidas a até 500 pontos por traço para exibição. Os resumos exportados da V3 e V4, quando presentes, são conferidos contra os valores recalculados. A V4 e a V5 preservam seus próprios identificadores e metadados de amostra. Os protocolos de validação cruzada da V1 e V2 ficam nos respectivos cards.

No manifesto atual, os identificadores exibidos correspondem aos nomes dos CSVs recebidos, pois o pacote não inclui links de versões de execução. A V1 tem três folds, configuração de `FAST_MODE` no notebook. O modo da V2 não vem no resumo. Os CSVs da V3 e da V4 têm 61.503 linhas cada, tamanho esperado do holdout estratificado de 20% sobre a base completa. Os arquivos `submission_v1.csv` e `submission_v2_history.csv` contêm previsões de submissão sem rótulos observados e ficam fora da avaliação.

A V5 relata 246.008 observações no desenvolvimento e 61.503 no holdout. Os grupos exportados correspondem às faixas de `APP_AGE_YEARS` do notebook. O importador verifica diferenças de nulos e tipos no CSV de qualidade e confere os totais com o relatório JSON.

O simulador rotulado usa os agregados de 1% a 99% do desenvolvimento. O importador confere a consistência dos totais, o limiar congelado para os custos originais de 1 e 10 e os quatro totais do holdout contra o CSV de previsões. Alterar os controles afeta apenas a análise no desenvolvimento. Precision sem nenhum sinal é exibida como indefinida.

### Distribuições no artigo

`v4.decision.scoreBins` contém bordas de 0 a 1 e dois vetores de contagens por população, na ordem classe positiva e negativa. O desenvolvimento é reconstruído pela diferença entre os totais cumulativos de verdadeiros e falsos positivos da grade de limiares. O holdout é agregado diretamente das probabilidades calibradas e dos rótulos. Cada faixa inclui o limite inferior e exclui o superior, com exceção da última faixa, que inclui 1. Os gráficos reagrupam essas contagens em faixas de 2 ou 5 pontos percentuais. O PSI publicado pela V5 usa cortes por quantis da referência, diferentes das faixas dos gráficos.

Para variáveis financeiras, o CSV disponível traz apenas PSI. As distribuições exigem contagens de referência e avaliação com bordas em comum. O export de calibração contém as previsões originais e o método selecionado no desenvolvimento. A comparação no holdout com a sigmoide exige um export dessa variante. O SHAP exportado é uma média por variável. Beeswarm e waterfall exigem contribuições por observação.

Execute `node --test tools/home_credit.test.js` para conferir as métricas, os casos de denominador zero e a correspondência entre histogramas e matrizes da V4.

## Gráficos opcionais

Salve os PNGs verificados em `assets/projects/home-credit/charts/` antes de rodar o importador.

- `shap_summary.png` pode ser exportado com `shap.summary_plot(..., show=False)` e `plt.savefig(..., bbox_inches="tight")`, usando o LightGBM explicativo e a mesma amostra de holdout da V4.
- `shap_waterfall.png` pode ser exportado para uma observação com publicação autorizada, usando a mesma saída do TreeExplainer e identificando a escala na figura.
- `population_distributions.png` pode ser exportado na V5 usando faixas comuns para referência e avaliação e proporções normalizadas por amostra. Identifique as variáveis e populações na figura.

Mantenha os CSVs de previsões, os IDs, os rótulos por solicitação e os dados da competição fora do repositório público. Confirme os termos da competição antes de publicar agregados ou evidências de observações individuais.
