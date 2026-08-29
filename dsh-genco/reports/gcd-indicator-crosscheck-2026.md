# gcd-indicator 口径交叉核验 CI 运行日志（留痕）

时间: 2026-08-29 14:40:06 +0800

```
  PASS  groups_present(A+B)
  PASS  methodology_nonempty:A_pdfcrop_paper_baselines
  PASS  A1.source_nonempty
  PASS  A1.uncertainty_nonempty
  PASS  A2.source_nonempty
  PASS  A2.uncertainty_nonempty
  PASS  A3.source_nonempty
  PASS  A3.uncertainty_nonempty
  PASS  A4.source_nonempty
  PASS  A4.uncertainty_nonempty
  PASS  methodology_nonempty:B_gcd_refine_qa
  PASS  B1.source_nonempty
  PASS  B1.uncertainty_nonempty
  PASS  B2.source_nonempty
  PASS  B2.uncertainty_nonempty
  PASS  B3.source_nonempty
  PASS  B3.uncertainty_nonempty
  PASS  A1.recall_recomputed(pred/targets=0.7140==0.7140)
  PASS  A1.predictions(357==357)
  PASS  A1.mean_score(0.2268==0.2268)
  PASS  A2.recall_recomputed(pred/targets=0.7140==0.7140)
  PASS  A2.predictions(357==357)
  PASS  A2.mean_score(0.2092==0.2092)
  PASS  A3.recall_recomputed(pred/targets=0.7240==0.7240)
  PASS  A3.predictions(362==362)
  PASS  A3.mean_score(0.2228==0.2228)
  PASS  A4.recall_recomputed(pred/targets=0.3800==0.3800)
  PASS  A4.predictions(190==190)
  PASS  A4.mean_score_in_list(0.1035)
  PASS  B1.threshold_maxDeltaPx(14==14)
  PASS  B1.qathreshold_matches
  PASS  B2.seed_present
  PASS  B2.modelVersion_present
  PASS  B3.token_reconcile(output-0=44==text.tokens=44)
  PASS  B1.uncertainty_nonempty
  PASS  B2.uncertainty_nonempty
  PASS  B3.uncertainty_nonempty
AUDIT_TRAIL_SHA256:
  35a3f9483932750cb7c7bf6080cdf2e254bc99a91ff315a1374784a897e35c00  reports/gcd-indicator-provenance-2026.json
  c14f6358d9aac9da20334fb66b0189b29b24124965a3076d208d597ad0127714  reports/real500-baseline-table-2026-06-28.md
  10311717c3fae50d79aebd675ee31e873f54263cde6144806006867d18366c58  reports/gcd-refine-regression-2026.json
  41c9ceab0b666b3870a282e9e8e56824cefcc84ec428998d3b0f8372f18a9da1  reports/gcd-refine-ci-sample-2026.json
RESULT: PASS (37/37)
exit=0
```
