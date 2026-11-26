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

`v4.decision.scoreBins` contém bordas de 0 a 1 e dois vetores de contagens por população, na ordem classe positiva e negativa. O desenvolvimento é reconstruído pela diferença entre os totais cumulativos de verdadeiros e falsos positivos da grade de limiares. O holdout é agregado diretamente das probabilidades calibradas e dos rótulos. Cada faixa inclui o limite inferior e exclui o superior, com exceção da última faixa, que inclui 1. O laboratório de decisão usa faixas de 2 pontos percentuais. Na ausência dos bins exatos da V5, o explorador do score escolhe cortes por decil aproximados na grade de 1 ponto percentual a partir dos totais de desenvolvimento. As contagens são exatas nessas bordas. O PSI da V5 usa seus próprios quantis.

### Exportações opcionais no Kaggle

Anexe `tools/kaggle_home_credit_exports.py` à sessão e importe as funções após rodar o notebook. Execute na V4:

```python
export_calibration_variants(OUTPUT, ProbabilityCalibrator, score_dev, y_dev_np, score_hold, y_hold_np)
```

O arquivo privado `v4_holdout_calibration_variants.csv` contém `target`, `score_blend_raw`, `probability_blend_sigmoid` e `probability_blend_isotonic` no mesmo holdout. O importador confere rótulos, scores brutos e a variante já publicada antes de aceitar o método alternativo. O navegador recebe somente curvas e métricas.

Na V5, use as mesmas variáveis e populações usadas para o PSI:

```python
populations = {"score": (pdev, phold)}
populations.update({name: (X_dev[name], X_hold[name]) for name in monitor_features})
export_stability_bins(OUT_V5, populations)
```

O arquivo `v5_stability_bins.csv` contém `feature,kind,upper,reference_count,evaluation_count`. As faixas numéricas são ordenadas e terminam com uma faixa aberta, seguida por `missing`. As duas últimas linhas do grupo têm limite superior vazio. O importador verifica os totais e recalcula o PSI suavizado para cada variável. O painel usa esses cortes exatos quando disponíveis.

O [CSV agregado recebido](v5_stability_bins.csv) usa o esquema detalhado `feature,bin,lower,upper,reference_count,evaluation_count,reference_pct,evaluation_pct`. Inclua-o no diretório passado a `--v5` para reproduzir a integração. As proporções do CSV estão entre 0 e 1. A importação verifica sequência, cobertura contínua de `-inf` a `inf`, faixa de ausentes, totais e proporções. O manifesto guarda apenas cortes finitos e contagens, com os ausentes no último par.

As sete variáveis somam 246.008 registros de desenvolvimento e 61.503 de holdout. Para as quatro que também estão no relatório original, o PSI bate com o publicado ao aplicar a mesma pseudocontagem de `1e-6` e a mesma renormalização. Os valores publicados permanecem intactos. O CSV não prova a identidade das linhas do split, então as distribuições são identificadas como exploratórias. O sentinela de `DAYS_EMPLOYED` permanece na faixa numérica em que foi exportado.

O export SHAP atual é uma média por variável. Beeswarm e waterfall exigem as contribuições por observação do LightGBM explicativo. Exporte apenas figuras revisadas ou exemplos autorizados conforme a seção abaixo.

O modo `full` da V3 à V5 requer 61.503 registros de holdout. O `FAST_MODE` padrão gera até 7.000. O modo `unknown` mantém outras amostras identificadas como não verificadas quanto ao modo.

Execute `node --test tools/home_credit.test.js` para conferir as métricas, os casos de denominador zero e a correspondência entre histogramas e matrizes da V4.

## Gráficos opcionais

Salve os PNGs verificados em `assets/projects/home-credit/charts/` antes de rodar o importador.

- `shap_summary.png` pode ser exportado com `shap.summary_plot(..., show=False)` e `plt.savefig(..., bbox_inches="tight")`, usando o LightGBM explicativo e a mesma amostra de holdout da V4.
- `shap_waterfall.png` pode ser exportado para uma observação com publicação autorizada, usando a mesma saída do TreeExplainer e identificando a escala na figura.
- `population_distributions.png` pode ser exportado na V5 usando faixas comuns para referência e avaliação e proporções normalizadas por amostra. Identifique as variáveis e populações na figura.

Mantenha os CSVs de previsões, os IDs, os rótulos por solicitação e os dados da competição fora do repositório público. Confirme os termos da competição antes de publicar agregados ou evidências de observações individuais.

## V4.1 independente

Acrescente `--v4-1 CAMINHO/home_credit_v4_1_exports.zip` ao comando de importação completo. O ZIP é lido diretamente e permanece privado. A chave pública `v4_1` é independente da chave `v4`; inclua as duas versões no comando para conservar ambas.

A V4.1 usa a média de três LightGBM de validação cruzada, semente 42, 125 atributos e holdout de 61.503 registros. O importador recalcula ROC-AUC, Average Precision, Brier e Log Loss das três colunas de previsão, usando o mesmo recorte do Log Loss em `[1e-7, 1-1e-7]`. Também confere as dez faixas por quantil de cada curva antes de exportar apenas pontos e métricas. Os menores Brier e Log Loss desta execução foram os das probabilidades originais.

O SHAP usa um LightGBM separado. O importador verifica as 125 médias absolutas contra as contribuições de 300 observações e publica densidades agregadas em faixas com no mínimo dez contribuições. A grade inicial tem passo 0,05 antes de juntar faixas adjacentes. Contagens de ausentes entre um e nove são ocultadas, e contribuições finitas para atributos ausentes permanecem na distribuição. O eixo representa a saída do explainer. O campo de escala do JSON original pede verificação, então a unidade exata permanece indefinida.

O beeswarm original e o waterfall ficam privados. O waterfall do ZIP contém valores de atributos de uma observação e o CSV individual não exporta o valor-base. O painel público exibe distribuições agregadas, médias absolutas e contagens por faixa.

O manifesto mantém `shapScale: "model_output_unverified"`. O waterfall original exibe saídas negativas, o que é incompatível com uma escala de probabilidades. O ZIP não declara `model_output` nem inclui o código ou o modelo explicativo para conferir a configuração. Para confirmar margem bruta ou log-odds, registre a configuração do TreeExplainer original e compare, na mesma amostra e classe, a soma do valor-base com as contribuições aos scores brutos do LightGBM. Se a escala for log-odds, converta apenas a saída total com a transformação logística para obter uma probabilidade.
