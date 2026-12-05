# مكتبة datafusion_query_builder للغة APL

مكتبة datafusion_query_builder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `datafusion_query_builder`.

## التثبيت

```
عمار مكتبة تحميل datafusion_query_builder
```

أو من داخل مشروعك:

```apl
استورد datafusion_query_builder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `datafusion_query_builder`، فلازم تكون متسطبة:

```
pip install datafusion-query-builder
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتافوسيون_كويري_بويلدير_رتّب_يكسبر` | `datafusion_query_builder.SortExpr` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري` | `datafusion_query_builder.Query` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_إلى_سقل` | `datafusion_query_builder.Query.to_sql` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_اتحاد` | `datafusion_query_builder.Query.union` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_اتحاد_كل` | `datafusion_query_builder.Query.union_all` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_اربط` | `datafusion_query_builder.Query.join` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_بويلدير_خطأ` | `datafusion_query_builder.QueryBuilderError` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_جمّع_حسب` | `datafusion_query_builder.Query.group_by` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_حد` | `datafusion_query_builder.Query.limit` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_سكالار` | `datafusion_query_builder.Query.scalar` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_سيليكت` | `datafusion_query_builder.Query.select` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_صفّي` | `datafusion_query_builder.Query.filter` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_فاليدات` | `datafusion_query_builder.Query.validate` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_فروم` | `datafusion_query_builder.Query.from_` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_كروس_اربط` | `datafusion_query_builder.Query.cross_join` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_مميز` | `datafusion_query_builder.Query.distinct` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_هافينج` | `datafusion_query_builder.Query.having` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_وردير_حسب` | `datafusion_query_builder.Query.order_by` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_وفسيت` | `datafusion_query_builder.Query.offset` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_وهير` | `datafusion_query_builder.Query.where_` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_ويث_ريكورسيف_كت` | `datafusion_query_builder.Query.with_recursive_cte` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_ويث_كت` | `datafusion_query_builder.Query.with_cte` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_يكسيبت` | `datafusion_query_builder.Query.except_` | دالة |
| `داتافوسيون_كويري_بويلدير_كويري_ينتيرسيكت` | `datafusion_query_builder.Query.intersect` | دالة |
| `داتافوسيون_كويري_بويلدير_ونبارسابل_سقل_خطأ` | `datafusion_query_builder.UnparsableSqlError` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر` | `datafusion_query_builder.Expr` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_اسك` | `datafusion_query_builder.Expr.asc` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_الياس` | `datafusion_query_builder.Expr.alias` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_بيتوين` | `datafusion_query_builder.Expr.between` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_ديسك` | `datafusion_query_builder.Expr.desc` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_صفّي` | `datafusion_query_builder.Expr.filter` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_كاست` | `datafusion_query_builder.Expr.cast` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_نوت_ين` | `datafusion_query_builder.Expr.not_in` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_هل_نوت_نول` | `datafusion_query_builder.Expr.is_not_null` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_هل_نول` | `datafusion_query_builder.Expr.is_null` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_هل_ين` | `datafusion_query_builder.Expr.is_in` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_وفير` | `datafusion_query_builder.Expr.over` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_يملك_أي_مفتاح` | `datafusion_query_builder.Expr.has_any_key` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_يملك_كل_مفاتيح` | `datafusion_query_builder.Expr.has_all_keys` | دالة |
| `داتافوسيون_كويري_بويلدير_يكسبر_يملك_مفتاح` | `datafusion_query_builder.Expr.has_key` | دالة |
