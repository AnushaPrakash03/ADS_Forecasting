import streamlit as st
import random

# Quiz questions database
QUIZ_QUESTIONS = [
    {
        "id": 1,
        "question": "A company observes sales increasing every December for the past 5 years. What type of pattern is this?",
        "options": [
            "A) Trend",
            "B) Seasonality",
            "C) Cyclical pattern",
            "D) Random noise"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: Trend refers to long-term directional movement (upward or downward) over time, not regular patterns at fixed intervals. If sales were consistently increasing every year (e.g., 10% growth annually), that would be a trend. The December spike is a repeating pattern, not a sustained direction.",
            "B": "✅ CORRECT: Seasonality refers to regular, predictable patterns that repeat at fixed intervals (daily, weekly, monthly, quarterly, yearly). The December spike repeating every year is classic seasonality, likely due to holiday shopping. Seasonal patterns have consistent periods (12 months in this case) and can be modeled using seasonal decomposition, seasonal ARIMA, or Holt-Winters methods.",
            "C": "❌ INCORRECT: Cyclical patterns are fluctuations that occur at irregular intervals, typically lasting more than one year, often tied to economic or business cycles (boom-bust cycles). Unlike seasonality (fixed 12-month period), cycles don't have fixed frequency. Economic recessions are cyclical, not seasonal.",
            "D": "❌ INCORRECT: Random noise is unpredictable variation with no pattern. The December spike is systematic and predictable (happens every December), so it's definitely not random. Noise is what remains after removing trend, seasonality, and cyclical components - it's the irregular residual variation."
        }
    },
    {
        "id": 2,
        "question": "What does stationarity mean in time series analysis?",
        "options": [
            "A) The series never changes",
            "B) Statistical properties (mean, variance) remain constant over time",
            "C) The series has no missing values",
            "D) The series is perfectly predictable"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: Stationarity doesn't mean the series is flat or unchanging! A stationary series can fluctuate - it just fluctuates around a constant mean with constant variance. For example, white noise (completely random) is stationary because its mean (0) and variance are constant, even though it changes every period. The key is statistical properties staying constant, not the values themselves.",
            "B": "✅ CORRECT: A stationary time series has constant mean, constant variance, and autocovariance that depends only on lag (not on time). Mathematically: E[Yₜ] = μ (constant mean), Var[Yₜ] = σ² (constant variance), Cov(Yₜ, Yₜ₋ₖ) depends only on k. Most forecasting models (ARIMA, etc.) require stationarity. Non-stationary series can be made stationary through differencing, detrending, or log transformation.",
            "C": "❌ INCORRECT: Stationarity is about statistical properties over time, not data completeness. Missing values are a data quality issue handled separately through imputation or interpolation. A complete dataset can be non-stationary (e.g., trending sales), and a stationary dataset can have missing values that need to be filled.",
            "D": "❌ INCORRECT: Stationarity doesn't imply perfect predictability! White noise is stationary but completely unpredictable (best forecast is always the mean). Conversely, a non-stationary trending series might be highly predictable in the short term. Stationarity is about statistical stability, not forecastability - though it does make many forecasting methods more effective."
        }
    },
    {
        "id": 3,
        "question": "In an ARIMA(2, 1, 2) model, what does the '1' represent?",
        "options": [
            "A) The number of autoregressive terms",
            "B) The order of differencing",
            "C) The number of moving average terms",
            "D) The seasonal period"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: The number of autoregressive (AR) terms is the FIRST parameter 'p' in ARIMA(p, d, q). In ARIMA(2, 1, 2), there are 2 AR terms, meaning the forecast uses 2 lagged values: Yₜ = φ₁Yₜ₋₁ + φ₂Yₜ₋₂ + ... The '1' is the middle parameter and represents differencing, not AR terms.",
            "B": "✅ CORRECT: In ARIMA(p, d, q), the middle parameter 'd' is the order of differencing needed to achieve stationarity. d=1 means first differencing: ΔYₜ = Yₜ - Yₜ₋₁. This removes linear trends. d=2 means second differencing: Δ²Yₜ = ΔYₜ - ΔYₜ₋₁, removing quadratic trends. Most time series need d=0, 1, or 2. The ADF test helps determine the appropriate d value. Our ARIMA(2,1,2) model differences the series once before fitting AR(2) and MA(2) components.",
            "C": "❌ INCORRECT: The number of moving average (MA) terms is the THIRD parameter 'q' in ARIMA(p, d, q). In ARIMA(2, 1, 2), there are 2 MA terms, meaning the model uses 2 lagged forecast errors: Yₜ = ... + θ₁εₜ₋₁ + θ₂εₜ₋₂. MA terms help capture short-term shocks that persist for a few periods.",
            "D": "❌ INCORRECT: Seasonal period is specified separately in Seasonal ARIMA notation: ARIMA(p,d,q)(P,D,Q)ₘ, where m is the seasonal period (12 for monthly data with yearly seasonality, 7 for daily data with weekly seasonality). The basic ARIMA(2,1,2) has no seasonal component. To add seasonality, you'd write something like ARIMA(2,1,2)(1,1,1)₁₂."
        }
    },
    {
        "id": 4,
        "question": "What is the main advantage of Holt-Winters Exponential Smoothing over simple exponential smoothing?",
        "options": [
            "A) It requires less computational power",
            "B) It can handle both trend and seasonality",
            "C) It always produces more accurate forecasts",
            "D) It doesn't require any parameters"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: Holt-Winters actually requires MORE computation than simple exponential smoothing because it maintains three components (level, trend, seasonal) with three smoothing parameters (α, β, γ), compared to simple smoothing's single component and parameter. However, computational cost is negligible on modern computers and shouldn't drive model selection.",
            "B": "✅ CORRECT: Holt-Winters extends exponential smoothing to capture both trend (long-term direction) and seasonality (repeating patterns). Simple exponential smoothing only captures level (no trend/seasonality). Holt's method adds trend but no seasonality. Holt-Winters adds both: Level equation, Trend equation, Seasonal equation. It can use additive (constant seasonal variation) or multiplicative (proportional seasonal variation) seasonality. This makes it ideal for series like retail sales with both growth trends and holiday seasonality.",
            "C": "❌ INCORRECT: No method ALWAYS produces the most accurate forecasts! Performance depends on data characteristics. Holt-Winters works well for data with trend and seasonality, but if your data has neither (stationary with noise), simple exponential smoothing might be better. If data is non-seasonal, Holt's method (trend but no seasonality) might be optimal. Always compare methods using holdout validation and metrics like MAPE, RMSE.",
            "D": "❌ INCORRECT: Holt-Winters requires MULTIPLE parameters that must be estimated or tuned: α (level smoothing), β (trend smoothing), γ (seasonal smoothing), plus initial values for level, trend, and seasonal indices. Some implementations optimize these automatically, but they're still there. Simple exponential smoothing has only one parameter (α). More parameters = more flexibility but also more complexity."
        }
    },
    {
        "id": 5,
        "question": "Which metric is most appropriate for comparing forecast accuracy across different scales of data?",
        "options": [
            "A) Mean Absolute Error (MAE)",
            "B) Root Mean Squared Error (RMSE)",
            "C) Mean Absolute Percentage Error (MAPE)",
            "D) R-squared"
        ],
        "correct": ["C"],
        "explanations": {
            "A": "❌ INCORRECT: MAE is scale-dependent - it's in the same units as your data. MAE of 50 means average error of 50 units, but is that good? For sales of $10K/month, 50 units is great. For sales of $100/month, 50 units is terrible. You cannot compare MAE across datasets with different scales (e.g., comparing sales in dollars vs. units sold, or forecasts for different products).",
            "B": "❌ INCORRECT: RMSE is also scale-dependent like MAE. It's in the same units as the data, making cross-scale comparison impossible. RMSE has the additional property of penalizing large errors more than MAE (due to squaring), which can be useful for detecting when a model makes occasional large mistakes, but it doesn't solve the scale problem.",
            "C": "✅ CORRECT: MAPE is scale-independent because it expresses error as a percentage: MAPE = (1/n)Σ|Actual - Forecast|/|Actual| × 100%. A MAPE of 5% means the same thing whether you're forecasting sales of $100 or $1M - you're off by 5% on average. This makes MAPE ideal for comparing forecast accuracy across different products, regions, or time periods with different scales. However, MAPE has weaknesses: undefined when actual=0, asymmetric (penalizes over-forecasts more than under-forecasts).",
            "D": "❌ INCORRECT: R² measures the proportion of variance explained, useful for regression but problematic for time series forecasting. R² is bounded [0,1] and scale-independent, but it doesn't measure forecast accuracy - it measures fit to historical data. A model can have high R² on training data but poor out-of-sample forecast accuracy. Also, R² isn't appropriate for comparing forecasts because it's computed on the same data used for fitting."
        }
    },
    {
        "id": 6,
        "question": "What does ACF (Autocorrelation Function) measure in time series analysis?",
        "options": [
            "A) The accuracy of forecasts",
            "B) The correlation between a series and its lagged values",
            "C) The trend strength in the series",
            "D) The seasonal period length"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: ACF doesn't measure forecast accuracy - that's what MAE, RMSE, MAPE are for. ACF is a diagnostic tool used BEFORE modeling to understand data structure. It shows how values correlate with their past values at different lags, helping you identify patterns (trend, seasonality, AR/MA order) and choose appropriate models. High accuracy comes from choosing the right model based on ACF analysis.",
            "B": "✅ CORRECT: ACF measures the correlation between Yₜ and Yₜ₋ₖ for different lags k. ACF(k) = Corr(Yₜ, Yₜ₋ₖ). It shows how past values influence current values. ACF plot patterns reveal important features: (1) Slow decay suggests non-stationarity (differencing needed), (2) Significant spike at lag 12 suggests yearly seasonality, (3) Sharp cutoff after lag q suggests MA(q) model, (4) Gradual decay suggests AR process. ACF is used alongside PACF to identify ARIMA orders (p, d, q).",
            "C": "❌ INCORRECT: While strong trends do cause high ACF at all lags (slow linear decay), ACF doesn't directly measure trend strength. Trend strength is better measured by decomposition methods that explicitly separate trend, seasonal, and irregular components, or by fitting a trend line and examining R². ACF shows the autocorrelation structure, which is affected by trend but isn't a direct measure of it.",
            "D": "❌ INCORRECT: While ACF can help identify seasonal period (significant spikes at seasonal lags like 12, 24, 36 for monthly data suggest yearly seasonality), it doesn't directly measure period length. You look for repeating patterns in ACF peaks to infer seasonality. Spectral analysis or seasonal decomposition are more direct methods for determining seasonal period. ACF is more about correlation strength than period identification."
        }
    },
    {
        "id": 7,
        "question": "Why is it important to split time series data chronologically (not randomly) into train and test sets?",
        "options": [
            "A) Random splitting gives better accuracy",
            "B) It preserves temporal dependency and prevents data leakage",
            "C) It's a convention with no technical reason",
            "D) Random splitting is actually preferred for time series"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: Random splitting actually gives MISLEADING accuracy that's artificially high! If you randomly split time series, your training data includes future observations that provide information about test set outcomes. This creates 'data leakage' where the model has unfair knowledge about what it's trying to predict. Your validation metrics will look great but fail in real-world deployment where you can't use future data.",
            "B": "✅ CORRECT: Chronological splitting (e.g., first 80% for training, last 20% for testing) simulates real forecasting: you train on past data and predict the future. This respects temporal ordering and prevents leakage. If you randomly split, a model trained on 2024 data could predict 2023 values it shouldn't know about. Chronological splitting also tests the crucial 'out-of-sample' performance - can the model forecast genuinely new data? In our examples, we trained on 2018-2023 and tested on 2024 to evaluate true forecast ability.",
            "C": "❌ INCORRECT: This is NOT just convention - it's a critical technical requirement! The temporal structure of time series data fundamentally differs from cross-sectional data. Values at time t depend on values at t-1, t-2, etc. Random splitting breaks these dependencies and creates impossible scenarios (training on future to predict past). This isn't a subjective choice but a logical necessity for valid evaluation.",
            "D": "❌ INCORRECT: Random splitting is NEVER appropriate for time series forecasting! It violates the temporal nature of the data and invalidates your evaluation. Random splitting might be used for time series classification tasks where each sequence is independent, but for forecasting (predicting future values of the same series), chronological splitting is mandatory. Using random splitting is a fundamental methodological error."
        }
    },
    {
        "id": 8,
        "question": "What is the purpose of differencing in time series analysis?",
        "options": [
            "A) To remove missing values",
            "B) To achieve stationarity by removing trend",
            "C) To increase forecast accuracy automatically",
            "D) To handle outliers"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: Differencing doesn't handle missing values - if anything, it can create MORE missing values (first difference loses the first observation). Missing values must be handled before differencing through imputation (forward fill, interpolation, mean substitution) or by excluding incomplete cases. Differencing is about transforming the series structure, not data cleaning.",
            "B": "✅ CORRECT: Differencing transforms a non-stationary series into a stationary one by removing trend. First differencing: ∇Yₜ = Yₜ - Yₜ₋₁ removes linear trend. Second differencing: ∇²Yₜ = ∇Yₜ - ∇Yₜ₋₁ removes quadratic trend. Seasonal differencing: Yₜ - Yₜ₋ₘ removes seasonal patterns (m=12 for monthly data). Most forecasting models require stationarity, so differencing is a crucial preprocessing step. The ADF test determines if differencing is needed. Our ARIMA(p,d,q) examples used d=1 or d=0 based on stationarity tests.",
            "C": "❌ INCORRECT: Differencing doesn't automatically improve accuracy - it's only beneficial when the original series is non-stationary. Over-differencing (differencing a stationary series) actually HURTS accuracy by adding unnecessary complexity and removing useful information. Under-differencing (not differencing when needed) also hurts by violating model assumptions. The key is differencing the RIGHT amount - typically 0, 1, or 2 times based on ADF/KPSS tests.",
            "D": "❌ INCORRECT: Differencing doesn't specifically handle outliers - it can actually AMPLIFY outlier effects! If Yₜ₋₁ is an outlier, differencing affects both ∇Yₜ₋₁ and ∇Yₜ. Outliers should be handled separately through robust methods (winsorizing, median-based statistics), outlier detection algorithms (IQR, Z-score), or by modeling them explicitly. Differencing is for removing trend/achieving stationarity, not outlier treatment."
        }
    },
    {
        "id": 9,
        "question": "In Random Forest forecasting with time series data, what is the most critical feature engineering step?",
        "options": [
            "A) Normalizing all features to [0,1]",
            "B) Creating lag features from past observations",
            "C) Using one-hot encoding for time variables",
            "D) Removing all correlated features"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: While feature scaling can help some algorithms (neural networks, SVMs), Random Forest is scale-invariant - it uses decision trees that split on thresholds, so scaling doesn't affect performance. Normalization is not harmful but also not critical. The critical step is creating temporal features that capture the time series dependencies that tree-based models can't automatically learn.",
            "B": "✅ CORRECT: Lag features are ESSENTIAL for tree-based models on time series because trees can't inherently capture temporal dependencies. You must explicitly create: (1) Lag features (sales_t-1, sales_t-7, sales_t-12), (2) Rolling statistics (rolling mean, std over windows), (3) Expanding statistics (cumulative sums/means). In our retail example, lag_12 (last year same month) was the most important feature. Without lags, Random Forest sees each time point independently and can't forecast - it needs past values as features to learn temporal patterns.",
            "C": "❌ INCORRECT: One-hot encoding for time variables (month, day of week) can be useful but isn't THE most critical step. Moreover, one-hot encoding has issues with cyclical time variables - December and January are adjacent but appear maximally distant with one-hot encoding. Cyclical encoding (sine/cosine transformations) is better: month_sin = sin(2π×month/12), month_cos = cos(2π×month/12). But lag features are still more critical than any time encoding method.",
            "D": "❌ INCORRECT: Removing correlated features is generally WRONG for Random Forest! RF handles multicollinearity well through random feature sampling at each split. Correlated features (like lag_1 and lag_2, or rolling_mean_7 and rolling_mean_14) provide redundant information but don't hurt RF performance and can improve robustness. In contrast, lag features are correlated by nature (yesterday's sales correlate with today's), but they're essential for forecasting. Don't remove them!"
        }
    },
    {
        "id": 10,
        "question": "What does it mean if your forecast has high bias but low variance?",
        "options": [
            "A) The model is overfitting",
            "B) The model is too simple and consistently misses the true pattern",
            "C) The forecast is perfect",
            "D) The data has too much noise"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: High bias + low variance is UNDERFITTING, not overfitting! Overfitting has LOW bias (fits training data well) but HIGH variance (predictions vary wildly with small data changes, poor generalization). Think of a complex model that memorizes training data but fails on new data. High bias means the model is too simple to capture the true pattern, consistently making the same type of error.",
            "B": "✅ CORRECT: High bias = systematic error (consistently wrong in the same direction), low variance = consistent predictions. This is underfitting - the model is too simple. Example: Using a straight line (simple exponential smoothing) for data with strong seasonality - it consistently under-predicts peaks and over-predicts troughs by similar amounts. Solution: increase model complexity (add seasonality, trend, use ARIMA instead of simple smoothing, add more features to ML models).",
            "C": "❌ INCORRECT: Perfect forecasts have LOW bias (no systematic error) AND low variance (consistent across datasets). High bias means systematic error exists - you're consistently wrong. Even though predictions are consistent (low variance), they're consistently wrong! Perfect forecasting is nearly impossible in practice; we aim for low bias and acceptable variance for the best bias-variance tradeoff.",
            "D": "❌ INCORRECT: Data noise affects variance (how much predictions fluctuate), but high bias comes from model inadequacy, not data noise. Noisy data typically leads to high variance (model fits noise, predictions are unstable). High bias means your model structure is wrong - for example, using ARIMA(0,0,0) (just mean forecast) for trending data. The solution is better model specification, not better data quality."
        }
    },
    {
        "id": 11,
        "question": "Why should you NOT use the same data for both model selection and performance evaluation?",
        "options": [
            "A) It's computationally inefficient",
            "B) It leads to overly optimistic performance estimates (data leakage)",
            "C) It violates statistical independence assumptions",
            "D) It's impossible to implement"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: Computational efficiency is not the issue - in fact, reusing data would be MORE efficient! The problem is validity, not speed. Using the same data for model selection (e.g., choosing ARIMA vs Holt-Winters based on MAPE) and then evaluating that chosen model on the same data gives overly optimistic performance estimates because you've optimized for that specific dataset.",
            "B": "✅ CORRECT: This is data leakage at the model selection level. If you compare 5 models on test set and pick the best, then report that best model's test set performance, you've 'peeked' at the test set during model selection. The performance is overly optimistic and won't generalize to new data. Solution: Use 3-way split: (1) Training set - fit models, (2) Validation set - select best model, (3) Test set - evaluate final chosen model. Or use time series cross-validation with multiple holdout periods. Never touch your test set until final evaluation!",
            "C": "❌ INCORRECT: While this answer has some truth, it's not the PRIMARY or most clear explanation. Statistical independence assumptions relate more to how we calculate confidence intervals and p-values. The main issue is more direct: you're essentially grading your own homework - you selected the model that performed best on certain data, so of course it performs well on that data! This inflates performance metrics and gives false confidence.",
            "D": "❌ INCORRECT: It's trivially easy to implement - just evaluate all models on the same test set and pick the best. That's the problem - it's SO easy that people do it by mistake! The correct approach (separate validation set for model selection) requires more careful data splitting but is still straightforward to implement: train on years 1-5, validate on year 6 (select model), test on year 7 (final evaluation)."
        }
    },
    {
        "id": 12,
        "question": "What is the 'horizon' in forecasting?",
        "options": [
            "A) The total length of the time series",
            "B) How far into the future you're predicting",
            "C) The number of features used",
            "D) The time period of your data"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: The total length of your historical time series is the 'sample size' or 'training window,' not the forecast horizon. Having 10 years of monthly data (120 observations) doesn't determine your horizon - you could forecast 1 month, 6 months, or 24 months ahead regardless of how much history you have. More history generally enables longer horizon forecasts, but they're conceptually different.",
            "B": "✅ CORRECT: Forecast horizon is the number of time periods ahead you're predicting. Short horizon (1-3 periods ahead) is generally easier and more accurate. Long horizon (12+ periods ahead) is harder - uncertainty compounds and recent patterns may not persist. In our examples: 1-month ahead vs 6-months ahead vs 1-year ahead are different horizons. Some models (exponential smoothing) produce forecasts that converge to constants at long horizons, while others (ARIMA) can show trending behavior. Always report your forecast horizon when stating accuracy!",
            "C": "❌ INCORRECT: The number of features is relevant for multivariate forecasting or ML models, but it's not the horizon. In our Random Forest example, we used 16+ features (lags, rolling stats, time indicators), but the horizon is how many periods ahead we forecast (12 months in the test set). Feature count affects model complexity; horizon affects forecast difficulty.",
            "D": "❌ INCORRECT: The time period (or frequency) is whether you have daily, weekly, monthly, quarterly, or yearly data. This is the 'granularity' or 'frequency' of your series, not the horizon. You can have monthly data (time period) and forecast 6 months ahead (horizon), or daily data (time period) and forecast 7 days ahead (horizon). These are independent concepts."
        }
    },
    {
        "id": 13,
        "question": "Which statement about seasonal decomposition is TRUE?",
        "options": [
            "A) It can only handle yearly seasonality",
            "B) Additive decomposition assumes constant seasonal variation",
            "C) Decomposition automatically improves forecast accuracy",
            "D) Decomposition requires stationary data"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: Seasonal decomposition handles ANY periodicity, not just yearly! You specify the seasonal period: 12 for monthly data with yearly patterns, 7 for daily data with weekly patterns, 24 for hourly data with daily patterns, 4 for quarterly data with yearly patterns, even 52 for weekly data with yearly patterns. The method is flexible - you tell it what period to look for. In our energy example, we could decompose hourly data with daily (24), weekly (168), or yearly (8760) seasonality.",
            "B": "✅ CORRECT: Additive decomposition assumes: Y = T + S + R (Trend + Seasonal + Residual), where seasonal component S has constant magnitude over time (e.g., December sales always $50K higher than average). Multiplicative decomposition assumes: Y = T × S × R, where seasonal variation is proportional to the level (e.g., December sales are 20% higher, so absolute difference grows as sales grow). Choose additive when seasonal fluctuations stay roughly constant; choose multiplicative when seasonal fluctuations grow with the level of the series.",
            "C": "❌ INCORRECT: Decomposition is a DIAGNOSTIC tool, not a forecasting method itself! It helps you understand components (trend strength, seasonal strength, residual patterns) to choose appropriate models. After decomposition, you still need to forecast each component separately or use the insights to select methods (if strong seasonality detected, use Holt-Winters or seasonal ARIMA). Decomposition doesn't automatically improve accuracy - it informs model selection.",
            "D": "❌ INCORRECT: Decomposition does NOT require stationarity! In fact, decomposition is often used to ACHIEVE stationarity by removing trend and seasonal components, leaving stationary residuals. You decompose non-stationary series to understand their structure. The residuals should ideally be stationary (white noise), but the original series typically isn't. Stationarity is an output goal, not an input requirement."
        }
    },
    {
        "id": 14,
        "question": "What is the main limitation of using MAPE (Mean Absolute Percentage Error) as a forecast accuracy metric?",
        "options": [
            "A) It's too complicated to calculate",
            "B) It's undefined when actual values are zero and asymmetric",
            "C) It can't be used for time series data",
            "D) It always gives optimistic estimates"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: MAPE is actually very simple to calculate: MAPE = (1/n)Σ|Actual - Forecast|/|Actual| × 100%. It's one of the most intuitive metrics - a MAPE of 5% means you're off by 5% on average. The calculation is straightforward and computationally trivial. The problems with MAPE are conceptual, not computational.",
            "B": "✅ CORRECT: MAPE has two critical flaws: (1) UNDEFINED when actual=0 (division by zero) - problematic for intermittent demand or new products with zero sales periods. (2) ASYMMETRIC - it penalizes over-forecasts more than under-forecasts of the same absolute magnitude. Example: Actual=100, Forecast=50 gives 50% error, but Actual=100, Forecast=150 gives 50% error. Seems symmetric? No! Over-forecasting by 100% (Actual=100, Forecast=200) gives 100% error, but under-forecasting by 50% (Actual=100, Forecast=50) also gives 50% error. This asymmetry biases model selection toward under-forecasting. Alternative: Symmetric MAPE (sMAPE) or use RMSE/MAE when actual values can be zero.",
            "C": "❌ INCORRECT: MAPE is commonly used for time series forecasting! It's one of the most popular metrics because it's scale-independent and intuitive (percentage error). It works fine for time series - we used it in both our examples (retail sales MAPE ~4%, energy demand MAPE ~2%). The time series nature of data doesn't prevent using MAPE; the actual=0 and asymmetry issues are the real limitations.",
            "D": "❌ INCORRECT: MAPE doesn't systematically give optimistic or pessimistic estimates - it measures actual forecast error. However, its asymmetry can BIAS model selection (favoring under-forecasting models), which might make your evaluation process prefer certain models. But MAPE itself honestly reports the percentage error of whatever forecast you give it. The bias is in how you might optimize for MAPE, not in MAPE calculation itself."
        }
    },
    {
        "id": 15,
        "question": "When forecasting hourly electricity demand, why might you use cyclical encoding (sin/cos) for hour of day instead of treating it as a numeric variable (0-23)?",
        "options": [
            "A) Cyclical encoding is always more accurate",
            "B) It captures the continuous nature - hour 23 is close to hour 0",
            "C) It reduces computational complexity",
            "D) It's required by ARIMA models"
        ],
        "correct": ["B"],
        "explanations": {
            "A": "❌ INCORRECT: No encoding method is ALWAYS more accurate - it depends on the model and data! For tree-based models (Random Forest), numeric encoding (0-23) often works fine because trees can split at any threshold. For linear models or neural networks, cyclical encoding is typically better because it represents the circular nature of time. The choice depends on your modeling approach and whether the circular relationship matters for your specific pattern.",
            "B": "✅ CORRECT: Time variables are cyclical - hour 23 and hour 0 are actually adjacent (11pm and midnight), but numerically they're 23 apart. Cyclical encoding using sin/cos preserves this: hour_sin = sin(2π×hour/24), hour_cos = cos(2π×hour/24). Now hours 0 and 23 have similar encoded values. Similarly for months: December and January are adjacent but numerically 11 apart. In our energy example, we used cyclical encoding because electricity demand at 11pm is similar to midnight demand - they should be close in feature space. This helps linear models and neural networks learn smoother patterns.",
            "C": "❌ INCORRECT: Cyclical encoding actually INCREASES complexity slightly - you create TWO features (sin and cos) instead of one numeric feature! The computational difference is negligible, but if anything, cyclical encoding uses more features and computation. The benefit is better representation of cyclical relationships, not computational efficiency. The sin/cos calculations are trivial compared to model training time.",
            "D": "❌ INCORRECT: ARIMA models don't use hour-of-day features at all! ARIMA works on univariate time series (just the values and time order), not on exogenous features like hour or day of week. ARIMA captures patterns through autoregressive lags and moving averages. Cyclical encoding is relevant for: (1) ML models (Random Forest, XGBoost, Neural Networks) that use hour as a feature, (2) Regression models with time variables. For ARIMA, you'd use seasonal ARIMA with period=24 for hourly data to capture daily patterns, not hour-of-day features."
        }
    }
]

def init_session_state():
    """Initialize session state variables"""
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'score' not in st.session_state:
        st.session_state.score = 0
    if 'answers' not in st.session_state:
        st.session_state.answers = {}
    if 'show_explanation' not in st.session_state:
        st.session_state.show_explanation = False
    if 'quiz_completed' not in st.session_state:
        st.session_state.quiz_completed = False
    if 'shuffled_questions' not in st.session_state:
        st.session_state.shuffled_questions = random.sample(QUIZ_QUESTIONS, len(QUIZ_QUESTIONS))

def reset_quiz():
    """Reset quiz to start over"""
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.answers = {}
    st.session_state.show_explanation = False
    st.session_state.quiz_completed = False
    st.session_state.shuffled_questions = random.sample(QUIZ_QUESTIONS, len(QUIZ_QUESTIONS))

def main():
    st.set_page_config(
        page_title="Forecasting Quiz",
        page_icon="📈",
        layout="wide"
    )
    
    # Custom CSS
    st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2E86AB;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .question-box {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 10px;
        border-left: 5px solid #2E86AB;
        margin-bottom: 2rem;
    }
    .score-box {
        background-color: #d4edda;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        font-size: 1.5rem;
        margin: 2rem 0;
        border: 2px solid #28a745;
    }
    .option-box {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 5px;
        background-color: #ffffff;
    }
    .correct-answer {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
    }
    .incorrect-answer {
        background-color: #f8d7da;
        border-left: 4px solid #dc3545;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    init_session_state()
    
    # Header
    st.markdown('<div class="main-header">📈 Forecasting Mastery Quiz</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Test Your Time Series Forecasting Knowledge</div>', unsafe_allow_html=True)
    
    # Sidebar info
    with st.sidebar:
        st.markdown("### 📚 Quiz Information")
        st.markdown(f"""
        - **Total Questions:** 15
        - **Current Progress:** {st.session_state.current_question + 1}/15
        - **Current Score:** {st.session_state.score}/{len(st.session_state.answers)}
        """)
        
        st.markdown("---")
        st.markdown("### 📖 Topics Covered")
        st.markdown("""
        - Seasonality & Patterns
        - Stationarity & Differencing
        - ARIMA Models
        - Exponential Smoothing
        - Forecast Accuracy Metrics
        - ACF & PACF Analysis
        - Train-Test Splitting
        - Feature Engineering
        - Bias-Variance Tradeoff
        - Model Selection
        - Forecast Horizon
        - Seasonal Decomposition
        - MAPE Limitations
        - Cyclical Encoding
        """)
        
        st.markdown("---")
        if st.button("🔄 Restart Quiz", use_container_width=True):
            reset_quiz()
            st.rerun()
    
    # Quiz completed
    if st.session_state.quiz_completed:
        st.balloons()
        
        final_score = st.session_state.score
        total_questions = len(QUIZ_QUESTIONS)
        percentage = (final_score / total_questions) * 100
        
        st.markdown(f'<div class="score-box">🎉 Quiz Completed!<br>Your Score: {final_score}/{total_questions} ({percentage:.1f}%)</div>', 
                   unsafe_allow_html=True)
        
        # Performance feedback
        if percentage >= 90:
            st.success("🌟 Outstanding! You have mastered time series forecasting!")
        elif percentage >= 75:
            st.success("✅ Excellent work! You have a strong understanding of forecasting!")
        elif percentage >= 60:
            st.info("👍 Good job! Review the explanations to strengthen your knowledge.")
        else:
            st.warning("📚 Keep learning! Review the material and try again.")
        
        # Review answers
        st.markdown("### 📝 Review Your Answers")
        
        for idx, q in enumerate(st.session_state.shuffled_questions):
            user_answer = st.session_state.answers.get(idx)
            correct_answers = q['correct']
            is_correct = user_answer in correct_answers
            
            with st.expander(f"Question {idx + 1}: {'✅' if is_correct else '❌'}"):
                st.markdown(f"**{q['question']}**")
                st.markdown(f"**Your Answer:** {user_answer}")
                st.markdown(f"**Correct Answer:** {', '.join(correct_answers)}")
                
                st.markdown("#### Detailed Explanations:")
                for option, explanation in q['explanations'].items():
                    if option in correct_answers:
                        st.markdown(f'<div class="option-box correct-answer">', unsafe_allow_html=True)
                    elif option == user_answer:
                        st.markdown(f'<div class="option-box incorrect-answer">', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="option-box">', unsafe_allow_html=True)
                    
                    st.markdown(explanation)
                    st.markdown('</div>', unsafe_allow_html=True)
        
        if st.button("🔄 Take Quiz Again", use_container_width=True):
            reset_quiz()
            st.rerun()
        
        return
    
    # Current question
    current_q = st.session_state.shuffled_questions[st.session_state.current_question]
    
    # Progress bar
    progress = (st.session_state.current_question) / len(QUIZ_QUESTIONS)
    st.progress(progress)
    
    # Question display
    st.markdown(f'<div class="question-box"><h3>Question {st.session_state.current_question + 1} of {len(QUIZ_QUESTIONS)}</h3><h4>{current_q["question"]}</h4></div>', 
                unsafe_allow_html=True)
    
    # Answer selection
    if not st.session_state.show_explanation:
        answer = st.radio(
            "Select your answer:",
            options=current_q['options'],
            key=f"q_{st.session_state.current_question}"
        )
        
        col1, col2, col3 = st.columns([1, 1, 3])
        
        with col1:
            if st.button("✅ Submit Answer", use_container_width=True):
                st.session_state.answers[st.session_state.current_question] = answer[0]
                if answer[0] in current_q['correct']:
                    st.session_state.score += 1
                st.session_state.show_explanation = True
                st.rerun()
    
    # Show explanation after submission
    if st.session_state.show_explanation:
        user_answer = st.session_state.answers[st.session_state.current_question]
        correct_answers = current_q['correct']
        is_correct = user_answer in correct_answers
        
        if is_correct:
            st.success("✅ Correct! Well done!")
        else:
            st.error(f"❌ Incorrect. The correct answer is: {', '.join(correct_answers)}")
        
        # Show all explanations
        st.markdown("### 📚 Detailed Explanations:")
        
        for option in current_q['options']:
            option_letter = option[0]
            explanation = current_q['explanations'][option_letter]
            
            if option_letter in correct_answers:
                st.markdown(f'<div class="option-box correct-answer">', unsafe_allow_html=True)
            elif option_letter == user_answer:
                st.markdown(f'<div class="option-box incorrect-answer">', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="option-box">', unsafe_allow_html=True)
            
            st.markdown(f"**{option}**")
            st.markdown(explanation)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Navigation
        col1, col2, col3 = st.columns([1, 1, 3])
        
        with col1:
            if st.session_state.current_question < len(QUIZ_QUESTIONS) - 1:
                if st.button("➡️ Next Question", use_container_width=True):
                    st.session_state.current_question += 1
                    st.session_state.show_explanation = False
                    st.rerun()
            else:
                if st.button("🏁 Finish Quiz", use_container_width=True):
                    st.session_state.quiz_completed = True
                    st.rerun()

if __name__ == "__main__":
    main()