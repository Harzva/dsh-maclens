# gcd-refine CI 运行日志（可复现性核验）

时间: 2026-08-29 14:35:45 +0800

## A) 回归归档 (archive shape)
== validating regression archive ==
  PASS  qaThreshold_present
  PASS  reproSeed_present
  PASS  modelVersion_present
  PASS  assertion:refined_nonempty
  PASS  assertion:reasoning_off
  PASS  assertion:text_split_recorded
  PASS  assertion:output_eq_text_tokens
  PASS  assertion:output_lt_maxTokens
  PASS  assertion:params_paramsSource_consistent
  PASS  assertion:variance_within_threshold
  PASS  runs_present(n=4)
  PASS  run:baseline.off.abstract.1 seed+modelVersion
  PASS  run:baseline.off.abstract.1 variance_within_threshold(maxΔ=0≤14)
  PASS  run:baseline.off.abstract.2 seed+modelVersion
  PASS  run:baseline.off.abstract.2 variance_within_threshold(maxΔ=14≤14)
  PASS  run:regression.off.abstract.1 seed+modelVersion
  PASS  run:regression.off.abstract.1 variance_within_threshold(maxΔ=7≤14)
  PASS  run:regression.off.abstract.2 seed+modelVersion
  PASS  run:regression.off.abstract.2 variance_within_threshold(maxΔ=0≤14)
RESULT: PASS
archive_exit=0

## B) 工具产出单样本 record (含 qa.withinThreshold)
== validating single gcd_refine record ==
  PASS  refined_nonempty
  PASS  seed_present(30398a14)
  PASS  modelVersion_present(deepseek-v4-flash)
  PASS  reasoning_off(sawReasoning=False)
  PASS  text_split_recorded
  PASS  output_eq_text_tokens(44)
  PASS  output_lt_maxTokens(44<900)
  PASS  params_present
  PASS  paramsSource_present
  PASS  variance_within_threshold(maxΔ=0≤14)
RESULT: PASS
sample_exit=0
