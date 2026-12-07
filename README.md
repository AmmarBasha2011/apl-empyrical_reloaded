# مكتبة empyrical_reloaded للغة APL

مكتبة empyrical للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `empyrical`.

## التثبيت

```
عمار مكتبة تحميل empyrical_reloaded
```

أو من داخل مشروعك:

```apl
استورد empyrical
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `empyrical`، فلازم تكون متسطبة:

```
pip install empyrical-reloaded
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 66، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمبيريكال_إحصاءات_أقصى_دراودون` | `empyrical.stats.max_drawdown` | دالة |
| `يمبيريكال_إحصاءات_اجريجات_ريتورنس` | `empyrical.stats.aggregate_returns` | دالة |
| `يمبيريكال_إحصاءات_الفا` | `empyrical.stats.alpha` | دالة |
| `يمبيريكال_إحصاءات_الفا_اليجنيد` | `empyrical.stats.alpha_aligned` | دالة |
| `يمبيريكال_إحصاءات_الفا_بيتا` | `empyrical.stats.alpha_beta` | دالة |
| `يمبيريكال_إحصاءات_الفا_بيتا_اليجنيد` | `empyrical.stats.alpha_beta_aligned` | دالة |
| `يمبيريكال_إحصاءات_انوال_ريتورن` | `empyrical.stats.annual_return` | دالة |
| `يمبيريكال_إحصاءات_انوال_فولاتيليتي` | `empyrical.stats.annual_volatility` | دالة |
| `يمبيريكال_إحصاءات_انواليزاتيون_عامل` | `empyrical.stats.annualization_factor` | دالة |
| `يمبيريكال_إحصاءات_باتينج_متوسط` | `empyrical.stats.batting_average` | دالة |
| `يمبيريكال_إحصاءات_بيتا` | `empyrical.stats.beta` | دالة |
| `يمبيريكال_إحصاءات_بيتا_اليجنيد` | `empyrical.stats.beta_aligned` | دالة |
| `يمبيريكال_إحصاءات_بيتا_فراجيليتي_هيوريستيك` | `empyrical.stats.beta_fragility_heuristic` | دالة |
| `يمبيريكال_إحصاءات_بيتا_فراجيليتي_هيوريستيك_اليجنيد` | `empyrical.stats.beta_fragility_heuristic_aligned` | دالة |
| `يمبيريكال_إحصاءات_جبد_ريسك_يستيماتيس` | `empyrical.stats.gpd_risk_estimates` | دالة |
| `يمبيريكال_إحصاءات_جبد_ريسك_يستيماتيس_اليجنيد` | `empyrical.stats.gpd_risk_estimates_aligned` | دالة |
| `يمبيريكال_إحصاءات_جبد_فار_كالكولاتور` | `empyrical.stats.gpd_var_calculator` | دالة |
| `يمبيريكال_إحصاءات_جبد_لوجليكيليهود` | `empyrical.stats.gpd_loglikelihood` | دالة |
| `يمبيريكال_إحصاءات_جبد_لوجليكيليهود_سكال_اند_شاب` | `empyrical.stats.gpd_loglikelihood_scale_and_shape` | دالة |
| `يمبيريكال_إحصاءات_جبد_لوجليكيليهود_سكال_اند_شاب_فاكتوري` | `empyrical.stats.gpd_loglikelihood_scale_and_shape_factory` | دالة |
| `يمبيريكال_إحصاءات_جبد_لوجليكيليهود_سكال_فقط` | `empyrical.stats.gpd_loglikelihood_scale_only` | دالة |
| `يمبيريكال_إحصاءات_جبد_لوجليكيليهود_سكال_فقط_فاكتوري` | `empyrical.stats.gpd_loglikelihood_scale_only_factory` | دالة |
| `يمبيريكال_إحصاءات_جبد_لوجليكيليهود_فاكتوري` | `empyrical.stats.gpd_loglikelihood_factory` | دالة |
| `يمبيريكال_إحصاءات_جبد_لوجليكيليهود_مينيميزير_اليجنيد` | `empyrical.stats.gpd_loglikelihood_minimizer_aligned` | دالة |
| `يمبيريكال_إحصاءات_جبد_يس_كالكولاتور` | `empyrical.stats.gpd_es_calculator` | دالة |
| `يمبيريكال_إحصاءات_دراودون_سيريس` | `empyrical.stats.drawdown_series` | دالة |
| `يمبيريكال_إحصاءات_دون_الفا_بيتا` | `empyrical.stats.down_alpha_beta` | دالة |
| `يمبيريكال_إحصاءات_دون_كابتور` | `empyrical.stats.down_capture` | دالة |
| `يمبيريكال_إحصاءات_دونسيد_ريسك` | `empyrical.stats.downside_risk` | دالة |
| `يمبيريكال_إحصاءات_ذيل_راتيو` | `empyrical.stats.tail_ratio` | دالة |
| `يمبيريكال_إحصاءات_رول_الفا_بيتا` | `empyrical.stats.roll_alpha_beta` | دالة |
| `يمبيريكال_إحصاءات_رول_دون_كابتور` | `empyrical.stats.roll_down_capture` | دالة |
| `يمبيريكال_إحصاءات_رول_دونسيز_ريسك` | `empyrical.stats.roll_downsize_risk` | دالة |
| `يمبيريكال_إحصاءات_رول_وب_دون_كابتور` | `empyrical.stats.roll_up_down_capture` | دالة |
| `يمبيريكال_إحصاءات_رول_وب_كابتور` | `empyrical.stats.roll_up_capture` | دالة |
| `يمبيريكال_إحصاءات_ستابيليتي_من_تيميسيريس` | `empyrical.stats.stability_of_timeseries` | دالة |
| `يمبيريكال_إحصاءات_سورتينو_راتيو` | `empyrical.stats.sortino_ratio` | دالة |
| `يمبيريكال_إحصاءات_سيمبل_ريتورنس` | `empyrical.stats.simple_returns` | دالة |
| `يمبيريكال_إحصاءات_شارب_راتيو` | `empyrical.stats.sharpe_ratio` | دالة |
| `يمبيريكال_إحصاءات_قيمة_عند_ريسك` | `empyrical.stats.value_at_risk` | دالة |
| `يمبيريكال_إحصاءات_كابتور` | `empyrical.stats.capture` | دالة |
| `يمبيريكال_إحصاءات_كاجر` | `empyrical.stats.cagr` | دالة |
| `يمبيريكال_إحصاءات_كالمار_راتيو` | `empyrical.stats.calmar_ratio` | دالة |
| `يمبيريكال_إحصاءات_كوم_ريتورنس` | `empyrical.stats.cum_returns` | دالة |
| `يمبيريكال_إحصاءات_كوم_ريتورنس_فينال` | `empyrical.stats.cum_returns_final` | دالة |
| `يمبيريكال_إحصاءات_كونديتيونال_قيمة_عند_ريسك` | `empyrical.stats.conditional_value_at_risk` | دالة |
| `يمبيريكال_إحصاءات_وب_الفا_بيتا` | `empyrical.stats.up_alpha_beta` | دالة |
| `يمبيريكال_إحصاءات_وب_دون_كابتور` | `empyrical.stats.up_down_capture` | دالة |
| `يمبيريكال_إحصاءات_وب_كابتور` | `empyrical.stats.up_capture` | دالة |
| `يمبيريكال_إحصاءات_وميجا_راتيو` | `empyrical.stats.omega_ratio` | دالة |
| `يمبيريكال_إحصاءات_يكسيس_شارب` | `empyrical.stats.excess_sharpe` | دالة |
| `يمبيريكال_ديبريكات_ديبريكاتيد` | `empyrical.deprecate.deprecated` | دالة |
| `يمبيريكال_وتيلس_افتراضي_ريتورنس_فونك` | `empyrical.utils.default_returns_func` | دالة |
| `يمبيريكال_وتيلس_بيانات_مسار` | `empyrical.utils.data_path` | دالة |
| `يمبيريكال_وتيلس_جلب_تريسوري_يلد` | `empyrical.utils.get_treasury_yield` | دالة |
| `يمبيريكال_وتيلس_جلب_ريتورنس_مخزّن` | `empyrical.utils.get_returns_cached` | دالة |
| `يمبيريكال_وتيلس_جلب_سيمبول_ريتورنس_فروم_ياهو` | `empyrical.utils.get_symbol_returns_from_yahoo` | دالة |
| `يمبيريكال_وتيلس_جلب_فاما_فرينتش` | `empyrical.utils.get_fama_french` | دالة |
| `يمبيريكال_وتيلس_جلب_وتك_تيميستامب` | `empyrical.utils.get_utc_timestamp` | دالة |
| `يمبيريكال_وتيلس_حمّل_بورتفوليو_ريسك_فاكتورس` | `empyrical.utils.load_portfolio_risk_factors` | دالة |
| `يمبيريكال_وتيلس_دون` | `empyrical.utils.down` | دالة |
| `يمبيريكال_وتيلس_ذاكرة_مؤقتة_دير` | `empyrical.utils.cache_dir` | دالة |
| `يمبيريكال_وتيلس_رول` | `empyrical.utils.roll` | دالة |
| `يمبيريكال_وتيلس_رولينج_نافذة` | `empyrical.utils.rolling_window` | دالة |
| `يمبيريكال_وتيلس_وب` | `empyrical.utils.up` | دالة |
| `يمبيريكال_وتيلس_ينسور_ديريكتوري` | `empyrical.utils.ensure_directory` | دالة |
| `يمبيريكال_DAILY` | `empyrical.DAILY` | ثابت |
| `يمبيريكال_إحصاءات_DAILY` | `empyrical.stats.DAILY` | ثابت |
| `يمبيريكال_إحصاءات_ابروكس_BDAYS_PER_YEAR` | `empyrical.stats.APPROX_BDAYS_PER_YEAR` | ثابت |
| `يمبيريكال_إحصاءات_كوارتيرلي` | `empyrical.stats.QUARTERLY` | ثابت |
| `يمبيريكال_إحصاءات_مونثلي` | `empyrical.stats.MONTHLY` | ثابت |
| `يمبيريكال_إحصاءات_ويكلي` | `empyrical.stats.WEEKLY` | ثابت |
| `يمبيريكال_إحصاءات_يرلي` | `empyrical.stats.YEARLY` | ثابت |
| `يمبيريكال_بيريودس_DAILY` | `empyrical.periods.DAILY` | ثابت |
| `يمبيريكال_بيريودس_QTRS_PER_YEAR` | `empyrical.periods.QTRS_PER_YEAR` | ثابت |
| `يمبيريكال_بيريودس_WEEKS_PER_YEAR` | `empyrical.periods.WEEKS_PER_YEAR` | ثابت |
| `يمبيريكال_بيريودس_ابروكس_BDAYS_PER_MONTH` | `empyrical.periods.APPROX_BDAYS_PER_MONTH` | ثابت |
| `يمبيريكال_بيريودس_ابروكس_BDAYS_PER_YEAR` | `empyrical.periods.APPROX_BDAYS_PER_YEAR` | ثابت |
| `يمبيريكال_بيريودس_كوارتيرلي` | `empyrical.periods.QUARTERLY` | ثابت |
| `يمبيريكال_بيريودس_مونثس_PER_YEAR` | `empyrical.periods.MONTHS_PER_YEAR` | ثابت |
| `يمبيريكال_بيريودس_مونثلي` | `empyrical.periods.MONTHLY` | ثابت |
| `يمبيريكال_بيريودس_ويكلي` | `empyrical.periods.WEEKLY` | ثابت |
| `يمبيريكال_بيريودس_يرلي` | `empyrical.periods.YEARLY` | ثابت |
| `يمبيريكال_كوارتيرلي` | `empyrical.QUARTERLY` | ثابت |
| `يمبيريكال_مونثلي` | `empyrical.MONTHLY` | ثابت |
| `يمبيريكال_ويكلي` | `empyrical.WEEKLY` | ثابت |
| `يمبيريكال_يرلي` | `empyrical.YEARLY` | ثابت |
