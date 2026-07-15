import io
import warnings
warnings.filterwarnings("ignore")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression

# ─────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="HeartGuard | Data Mining Heart Failure",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# Premium Light UI Styling
# ─────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ── Global ── */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 50%, #e8edf5 100%);
        color: #0f172a;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
        border-right: 1px solid rgba(79, 70, 229, 0.12);
    }
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #4f46e5;
    }

    /* ── Main container ── */
    .main .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 1300px;
    }

    /* ── Tabs ── */
    [data-testid="stTabs"] [role="tablist"] {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 12px;
        padding: 4px;
        border: 1px solid rgba(79, 70, 229, 0.15);
        gap: 4px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    [data-testid="stTabs"] [role="tab"] {
        border-radius: 8px;
        padding: 8px 20px;
        color: #64748b;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    [data-testid="stTabs"] [role="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        color: white;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
    }

    /* ── Metric cards ── */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #ffffff, #f8f9ff);
        border: 1px solid rgba(79, 70, 229, 0.15);
        border-radius: 14px;
        padding: 16px 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(79, 70, 229, 0.12);
    }
    [data-testid="stMetricValue"] {
        font-size: 1.6rem !important;
        font-weight: 700 !important;
        color: #4f46e5 !important;
    }
    [data-testid="stMetricLabel"] {
        color: #475569 !important;
        font-weight: 500 !important;
    }

    /* ── Buttons ── */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #4f46e5, #7c3aed);
        border: none;
        border-radius: 10px;
        color: white;
        font-weight: 600;
        padding: 0.55rem 1.5rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(79, 70, 229, 0.3);
    }
    .stButton > button[kind="primary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(79, 70, 229, 0.45);
    }
    .stButton > button {
        border-radius: 10px;
        font-weight: 500;
        border: 1px solid rgba(79, 70, 229, 0.2);
        background: rgba(79, 70, 229, 0.05);
        color: #4f46e5;
        transition: all 0.2s ease;
    }
    .stButton > button:hover {
        border-color: rgba(79, 70, 229, 0.45);
        background: rgba(79, 70, 229, 0.1);
    }

    /* ── Dataframes ── */
    [data-testid="stDataFrame"] {
        border: 1px solid rgba(79, 70, 229, 0.1);
        border-radius: 12px;
        overflow: hidden;
        background: white;
        box-shadow: 0 4px 12px rgba(0,0,0,0.03);
    }

    /* ── Alerts ── */
    [data-testid="stAlert"] {
        border-radius: 12px;
        border-left-width: 4px;
    }

    /* ── Section headers ── */
    .section-header {
        font-size: 1.0rem;
        font-weight: 700;
        color: #4f46e5;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 0.6rem;
        padding-bottom: 0.4rem;
        border-bottom: 2px solid rgba(79, 70, 229, 0.2);
    }

    /* ── Hero banner ── */
    .hero-banner {
        background: linear-gradient(135deg, rgba(79,70,229,0.06) 0%, rgba(124,58,237,0.04) 50%, rgba(236,72,153,0.03) 100%);
        border: 1px solid rgba(79, 70, 229, 0.15);
        border-radius: 20px;
        padding: 28px 36px;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
        box-shadow: 0 4px 20px rgba(79, 70, 229, 0.06);
    }
    .hero-banner::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -10%;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(79,70,229,0.08) 0%, transparent 70%);
        border-radius: 50%;
    }
    .hero-title {
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #4f46e5, #c026d3, #2563eb);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
        line-height: 1.2;
    }
    .hero-subtitle {
        color: #475569;
        font-size: 1rem;
        margin-top: 0.5rem;
        font-weight: 400;
    }

    /* ── Criteria badge ── */
    .badge-pass {
        background: rgba(34, 197, 94, 0.1);
        border: 1px solid rgba(34, 197, 94, 0.35);
        color: #16a34a;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
    }
    .badge-fail {
        background: rgba(239, 68, 68, 0.08);
        border: 1px solid rgba(239, 68, 68, 0.3);
        color: #dc2626;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
    }

    /* ── Upload area ── */
    [data-testid="stFileUploader"] {
        border: 2px dashed rgba(99, 102, 241, 0.3) !important;
        border-radius: 12px;
        background: rgba(99, 102, 241, 0.04);
        transition: border-color 0.2s;
    }
    [data-testid="stFileUploader"]:hover {
        border-color: rgba(99, 102, 241, 0.6) !important;
    }

    /* ── Select/Number inputs ── */
    [data-testid="stSelectbox"] > div, [data-testid="stNumberInput"] > div {
        border-color: rgba(79, 70, 229, 0.2) !important;
        background: white !important;
        border-radius: 10px !important;
        color: #0f172a !important;
    }
    .stSlider [data-testid="stSlider"] {
        color: #4f46e5 !important;
    }

    /* ── Small note ── */
    .small-note { color: #64748b; font-size: 0.85rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────
DEFAULT_DATASET = "heart_failure_clinical_records.csv"
DEFAULT_TARGET = "DEATH_EVENT"
MODEL_OPTIONS = ["Logistic Regression", "Naive Bayes", "SVM", "K-NN", "Decision Tree"]
BINARY_COLUMNS = {
    "anaemia": {0: "Tidak", 1: "Ya"},
    "diabetes": {0: "Tidak", 1: "Ya"},
    "high_blood_pressure": {0: "Tidak", 1: "Ya"},
    "sex": {0: "Perempuan", 1: "Laki-laki"},
    "smoking": {0: "Tidak", 1: "Ya"},
    "DEATH_EVENT": {0: "Selamat", 1: "Meninggal"},
}

PLOTLY_TEMPLATE = "plotly_white"
CHART_COLORS = ["#4f46e5", "#ec4899", "#06b6d4", "#f59e0b", "#10b981"]

# ─────────────────────────────────────────────
# Data helpers
# ─────────────────────────────────────────────
@st.cache_data
def load_default_data() -> pd.DataFrame:
    return pd.read_csv(DEFAULT_DATASET)


def load_uploaded_data(uploaded_file) -> pd.DataFrame:
    return pd.read_csv(uploaded_file)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned.columns = cleaned.columns.str.strip()
    for col in cleaned.columns:
        if cleaned[col].dtype == "object":
            converted = pd.to_numeric(cleaned[col], errors="ignore")
            cleaned[col] = converted
    return cleaned


# ─────────────────────────────────────────────
# Model helpers
# ─────────────────────────────────────────────
def get_model(model_name: str, random_state: int):
    models = {
        "Logistic Regression": LogisticRegression(
            max_iter=2000, class_weight="balanced", random_state=random_state, C=1.0
        ),
        "Naive Bayes": GaussianNB(),
        "SVM": SVC(
            kernel="rbf", probability=True, class_weight="balanced",
            random_state=random_state, C=1.5, gamma="scale",
        ),
        "K-NN": KNeighborsClassifier(n_neighbors=7, weights="distance"),
        "Decision Tree": DecisionTreeClassifier(
            max_depth=6, min_samples_leaf=8, class_weight="balanced",
            random_state=random_state,
        ),
    }
    return models[model_name]


def make_preprocessor(features: pd.DataFrame, scale_numeric: bool = True):
    numeric_features = features.select_dtypes(include=np.number).columns.tolist()
    categorical_features = [c for c in features.columns if c not in numeric_features]

    numeric_steps = [("imputer", SimpleImputer(strategy="median"))]
    if scale_numeric:
        numeric_steps.append(("scaler", StandardScaler()))

    transformers = []
    if numeric_features:
        transformers.append(("num", Pipeline(numeric_steps), numeric_features))
    if categorical_features:
        transformers.append((
            "cat",
            Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore")),
            ]),
            categorical_features,
        ))

    return ColumnTransformer(transformers=transformers), numeric_features, categorical_features


def train_classifier(
    df: pd.DataFrame,
    target_column: str,
    feature_columns: list,
    model_name: str,
    test_size: float,
    random_state: int,
):
    X = df[feature_columns]
    y = df[target_column]

    stratify = y if y.nunique() > 1 and y.value_counts().min() >= 2 else None
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=stratify
    )

    scale_numeric = model_name in {"Logistic Regression", "SVM", "K-NN", "Naive Bayes"}
    preprocessor, numeric_features, categorical_features = make_preprocessor(
        X_train, scale_numeric=scale_numeric
    )

    pipeline = Pipeline([
        ("preprocess", preprocessor),
        ("model", get_model(model_name, random_state)),
    ])
    pipeline.fit(X_train, y_train)

    y_train_pred = pipeline.predict(X_train)
    y_test_pred = pipeline.predict(X_test)

    # Cross-validation (5-fold stratified)
    cv_scores = cross_val_score(
        pipeline, X, y,
        cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=random_state),
        scoring="accuracy",
    )

    metrics = {
        "train_accuracy": accuracy_score(y_train, y_train_pred),
        "test_accuracy": accuracy_score(y_test, y_test_pred),
        "precision": precision_score(y_test, y_test_pred, average="weighted", zero_division=0),
        "recall": recall_score(y_test, y_test_pred, average="weighted", zero_division=0),
        "f1": f1_score(y_test, y_test_pred, average="weighted", zero_division=0),
        "cv_mean": cv_scores.mean(),
        "cv_std": cv_scores.std(),
    }

    return {
        "pipeline": pipeline,
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "y_train_pred": y_train_pred,
        "y_test_pred": y_test_pred,
        "metrics": metrics,
        "numeric_features": numeric_features,
        "categorical_features": categorical_features,
    }


def compare_all_models(
    df: pd.DataFrame,
    target_column: str,
    feature_columns: list,
    test_size: float,
    random_state: int,
):
    rows, results = [], {}
    for name in MODEL_OPTIONS:
        r = train_classifier(df, target_column, feature_columns, name, test_size, random_state)
        results[name] = r
        rows.append({
            "Algoritma": name,
            "Akurasi Train": r["metrics"]["train_accuracy"],
            "Akurasi Test": r["metrics"]["test_accuracy"],
            "CV Mean": r["metrics"]["cv_mean"],
            "Precision": r["metrics"]["precision"],
            "Recall": r["metrics"]["recall"],
            "F1-Score": r["metrics"]["f1"],
            "✅ Train≥80%": r["metrics"]["train_accuracy"] >= 0.80,
            "✅ Test≥85%": r["metrics"]["test_accuracy"] >= 0.85,
        })

    comparison_df = pd.DataFrame(rows).sort_values(
        ["Akurasi Test", "F1-Score", "Akurasi Train"], ascending=False
    )
    best_model_name = comparison_df.iloc[0]["Algoritma"]
    return comparison_df, results, best_model_name


# ─────────────────────────────────────────────
# Render helpers
# ─────────────────────────────────────────────
def render_metric_cards(metrics: dict, model_name: str):
    cols = st.columns(5)
    train_ok = metrics["train_accuracy"] >= 0.80
    test_ok = metrics["test_accuracy"] >= 0.85

    cards = [
        ("🎯 Akurasi Train", metrics["train_accuracy"], train_ok),
        ("🏆 Akurasi Test", metrics["test_accuracy"], test_ok),
        ("📊 Precision", metrics["precision"], None),
        ("🔁 Recall", metrics["recall"], None),
        ("⚖️ F1-Score", metrics["f1"], None),
    ]
    for col, (label, value, ok) in zip(cols, cards):
        delta = None
        if ok is True:
            delta = "✅ Memenuhi kriteria"
        elif ok is False:
            delta = "⚠️ Belum memenuhi"
        col.metric(label, f"{value * 100:.2f}%", delta=delta)


def render_confusion_matrix(y_true, y_pred, target_column: str):
    labels = sorted(pd.Series(y_true).dropna().unique().tolist())
    tick_labels = [
        str(BINARY_COLUMNS.get(target_column, {}).get(l, l)) for l in labels
    ]
    cm = confusion_matrix(y_true, y_pred, labels=labels)

    fig, ax = plt.subplots(figsize=(5.5, 4.5))
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")
    sns.heatmap(
        cm, annot=True, fmt="d", cmap="Blues",
        xticklabels=tick_labels, yticklabels=tick_labels,
        ax=ax, linewidths=0.5, linecolor="#e2e8f0",
        annot_kws={"size": 14, "weight": "bold"},
    )
    ax.set_xlabel("Prediksi", color="#475569", fontsize=11)
    ax.set_ylabel("Aktual", color="#475569", fontsize=11)
    ax.set_title("Confusion Matrix", color="#4f46e5", fontsize=13, fontweight="bold", pad=12)
    ax.tick_params(colors="#334155")
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close()


def render_roc_curve(result, target_column: str):
    y_test = result["y_test"]
    pipeline = result["pipeline"]
    X_test = result["X_test"]

    if y_test.nunique() != 2 or not hasattr(pipeline, "predict_proba"):
        st.info("ROC Curve hanya untuk klasifikasi biner dengan probabilitas.")
        return

    classes = list(pipeline.classes_)
    pos_label = sorted(classes)[-1]
    pos_idx = classes.index(pos_label)
    y_score = pipeline.predict_proba(X_test)[:, pos_idx]
    fpr, tpr, _ = roc_curve(y_test, y_score, pos_label=pos_label)
    auc_score = roc_auc_score(y_test, y_score)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=fpr, y=tpr, mode="lines", name=f"AUC = {auc_score:.4f}",
        line=dict(color="#a78bfa", width=2.5),
        fill="tozeroy", fillcolor="rgba(167, 139, 250, 0.08)",
    ))
    fig.add_trace(go.Scatter(
        x=[0, 1], y=[0, 1], mode="lines", name="Random Classifier",
        line=dict(color="#64748b", dash="dash", width=1.5),
    ))
    fig.update_layout(
        template=PLOTLY_TEMPLATE,
        title=f"ROC Curve — AUC = {auc_score:.4f}",
        xaxis_title="False Positive Rate",
        yaxis_title="True Positive Rate",
        legend=dict(x=0.6, y=0.1),
        plot_bgcolor="rgba(248,250,252,1)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#334155"),
    )
    st.plotly_chart(fig, use_container_width=True)


def render_feature_importance(result, model_name: str, feature_columns: list):
    """Show feature importance. Falls back to permutation importance for models without native support."""
    model = result["pipeline"].named_steps["model"]
    preprocessor = result["pipeline"].named_steps["preprocess"]

    try:
        feature_names = preprocessor.get_feature_names_out()
        feature_names = [n.split("__", 1)[-1] for n in feature_names]
    except Exception:
        feature_names = feature_columns

    importance_values = None
    importance_label = "Importance"
    chart_title = f"Feature Importance — {model_name}"

    if hasattr(model, "feature_importances_"):
        importance_values = model.feature_importances_
        importance_label = "Importance (Gini)"
    elif hasattr(model, "coef_"):
        importance_values = np.abs(model.coef_).mean(axis=0)
        importance_label = "Koefisien Absolut"
        chart_title = f"Feature Coefficients — {model_name}"
    else:
        # Permutation importance fallback (KNN, Naive Bayes)
        with st.spinner("Menghitung permutation importance..."):
            perm = permutation_importance(
                result["pipeline"], result["X_test"], result["y_test"],
                n_repeats=20, random_state=42, scoring="accuracy",
            )
        importance_values = perm.importances_mean
        # Permutation importance is on original feature space
        feature_names = list(feature_columns)
        importance_label = "Permutation Importance"
        chart_title = f"Permutation Feature Importance — {model_name}"

    if importance_values is None:
        st.info("Feature importance tidak tersedia untuk model ini.")
        return

    # Trim to min length to be safe
    n = min(len(feature_names), len(importance_values))
    importance_df = pd.DataFrame({
        "Fitur": feature_names[:n],
        importance_label: importance_values[:n],
    }).sort_values(importance_label, ascending=False).head(15)

    fig = px.bar(
        importance_df,
        x=importance_label,
        y="Fitur",
        orientation="h",
        title=chart_title,
        color=importance_label,
        color_continuous_scale=["#6366f1", "#a78bfa", "#ec4899"],
        template=PLOTLY_TEMPLATE,
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(13,17,23,0.8)",
        font=dict(color="#94a3b8"),
        coloraxis_showscale=False,
        yaxis=dict(autorange="reversed"),
    )
    st.plotly_chart(fig, use_container_width=True)


def render_prediction_form(df: pd.DataFrame, result, feature_columns: list, target_column: str):
    st.markdown(
        "<div class='section-header'>🔮 Prediksi Data Baru</div>",
        unsafe_allow_html=True
    )
    st.caption("Isi nilai fitur pasien, lalu klik **Jalankan Prediksi**.")

    input_data = {}
    cols_ui = st.columns(3)
    for idx, col in enumerate(feature_columns):
        series = df[col].dropna()
        target_col_ui = cols_ui[idx % 3]

        if col in BINARY_COLUMNS and set(series.unique()).issubset({0, 1}):
            labels = BINARY_COLUMNS[col]
            selected = target_col_ui.selectbox(
                col, options=list(labels.values()), index=0, key=f"pred_{col}"
            )
            input_data[col] = {v: k for k, v in labels.items()}[selected]
        elif pd.api.types.is_numeric_dtype(df[col]):
            mn, mx, med = float(series.min()), float(series.max()), float(series.median())
            step = max((mx - mn) / 100, 0.01)
            input_data[col] = target_col_ui.number_input(
                col, min_value=mn, max_value=mx, value=med, step=step, key=f"pred_{col}"
            )
        else:
            values = sorted(series.astype(str).unique().tolist())
            input_data[col] = target_col_ui.selectbox(col, options=values, key=f"pred_{col}")

    st.write("")
    if st.button("🚀 Jalankan Prediksi", type="primary", use_container_width=False):
        input_df = pd.DataFrame([input_data])
        prediction = result["pipeline"].predict(input_df)[0]
        label = BINARY_COLUMNS.get(target_column, {}).get(prediction, prediction)

        # Color-coded result
        color = "#ef4444" if prediction == 1 else "#22c55e"
        icon = "💀" if prediction == 1 else "💚"
        st.markdown(
            f"""
            <div style='background:rgba({"239,68,68" if prediction==1 else "34,197,94"},0.1);
                        border:1.5px solid {"#ef4444" if prediction==1 else "#22c55e"};
                        border-radius:14px; padding:18px 24px; margin-top:1rem;'>
                <span style='font-size:1.5rem'>{icon}</span>
                <span style='font-size:1.2rem; font-weight:700; color:{color}; margin-left:10px;'>
                    Hasil Prediksi: {label}
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if hasattr(result["pipeline"], "predict_proba"):
            probs = result["pipeline"].predict_proba(input_df)[0]
            prob_df = pd.DataFrame({
                "Kelas": [
                    BINARY_COLUMNS.get(target_column, {}).get(c, c)
                    for c in result["pipeline"].classes_
                ],
                "Probabilitas": probs,
            })
            fig = px.bar(
                prob_df, x="Kelas", y="Probabilitas",
                color="Kelas", range_y=[0, 1],
                color_discrete_sequence=["#22c55e", "#ef4444"],
                template=PLOTLY_TEMPLATE,
                title="Distribusi Probabilitas Prediksi",
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(13,17,23,0.8)",
                font=dict(color="#94a3b8"),
                showlegend=False,
            )
            st.plotly_chart(fig, use_container_width=True)


def make_downloadable_predictions(result, target_column: str) -> bytes:
    pred_df = result["X_test"].copy()
    pred_df[f"{target_column}_aktual"] = result["y_test"].values
    pred_df[f"{target_column}_prediksi"] = result["y_test_pred"]
    buf = io.StringIO()
    pred_df.to_csv(buf, index=False)
    return buf.getvalue().encode("utf-8")


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
        <div style='text-align:center; padding: 12px 0 20px;'>
            <div style='font-size:2.5rem;'>❤️</div>
            <div style='font-size:1.1rem; font-weight:700; color:#a78bfa;'>HeartGuard</div>
            <div style='font-size:0.78rem; color:#64748b;'>Data Mining Heart Failure</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.divider()

    st.markdown("**📂 Dataset**")
    uploaded_file = st.file_uploader("Upload dataset CSV", type=["csv"], label_visibility="collapsed")

    st.divider()
    st.markdown("**⚙️ Konfigurasi Model**")

    auto_select_model = st.checkbox("Pilih model terbaik otomatis", value=True)
    model_name = st.selectbox(
        "Algoritma",
        MODEL_OPTIONS,
        index=4,
        disabled=auto_select_model,
    )
    test_size = st.slider("Proporsi data test", 0.10, 0.40, 0.20, 0.05)
    random_state = st.number_input("Random state", min_value=0, max_value=9999, value=42)

    st.divider()
    st.markdown(
        """
        <div style='font-size:0.78rem; color:#475569; line-height:1.6;'>
        <b style='color:#7c3aed;'>Kriteria Sangat Baik:</b><br>
        ✔ Minimal 5.000 baris data<br>
        ✔ Akurasi Train ≥ 80%<br>
        ✔ Akurasi Test ≥ 85%
        </div>
        """,
        unsafe_allow_html=True,
    )

# ─────────────────────────────────────────────
# LOAD DATA
# ─────────────────────────────────────────────
try:
    raw_df = load_uploaded_data(uploaded_file) if uploaded_file else load_default_data()
except FileNotFoundError:
    st.error(f"File default `{DEFAULT_DATASET}` tidak ditemukan. Upload dataset CSV dari sidebar.")
    st.stop()
except Exception as exc:
    st.error(f"Dataset gagal dibaca: {exc}")
    st.stop()

df = clean_data(raw_df)

if df.empty:
    st.error("Dataset kosong setelah pembersihan.")
    st.stop()

# Target & feature selection (sidebar)
target_default_index = (
    df.columns.get_loc(DEFAULT_TARGET) if DEFAULT_TARGET in df.columns else len(df.columns) - 1
)
target_column = st.sidebar.selectbox(
    "Kolom target", options=df.columns.tolist(), index=target_default_index
)
candidate_features = [c for c in df.columns if c != target_column]
feature_columns = st.sidebar.multiselect(
    "Fitur yang digunakan", options=candidate_features, default=candidate_features
)

if len(feature_columns) < 1:
    st.warning("Pilih minimal satu fitur untuk melatih model.")
    st.stop()
if df[target_column].nunique() < 2:
    st.error("Kolom target harus memiliki minimal dua kelas.")
    st.stop()

# ─────────────────────────────────────────────
# TRAIN MODELS
# ─────────────────────────────────────────────
try:
    if auto_select_model:
        with st.spinner("🔄 Membandingkan semua algoritma — harap tunggu..."):
            comparison_df, model_results, selected_model_name = compare_all_models(
                df=df,
                target_column=target_column,
                feature_columns=feature_columns,
                test_size=test_size,
                random_state=int(random_state),
            )
        result = model_results[selected_model_name]
    else:
        comparison_df = None
        selected_model_name = model_name
        with st.spinner(f"🔄 Melatih {model_name}..."):
            result = train_classifier(
                df=df,
                target_column=target_column,
                feature_columns=feature_columns,
                model_name=selected_model_name,
                test_size=test_size,
                random_state=int(random_state),
            )
except Exception as exc:
    st.error(f"Model gagal dilatih: {exc}")
    st.stop()

# ─────────────────────────────────────────────
# HERO BANNER
# ─────────────────────────────────────────────
st.markdown(
    f"""
    <div class='hero-banner'>
        <div class='hero-title'>HeartGuard ❤️</div>
        <div class='hero-subtitle'>
            Klasifikasi risiko kematian pasien gagal jantung menggunakan Machine Learning.<br>
            Model aktif: <strong style='color:#a78bfa;'>{selected_model_name}</strong>
            &nbsp;·&nbsp; Dataset: <strong style='color:#a78bfa;'>{df.shape[0]:,} baris, {df.shape[1]} kolom</strong>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────
overview_tab, visual_tab, model_tab, predict_tab = st.tabs(
    ["📋 Ringkasan Data", "📊 Visualisasi", "🤖 Model & Evaluasi", "🔮 Prediksi"]
)

# ══════════════════════════════════════════════
# TAB 1 — RINGKASAN DATA
# ══════════════════════════════════════════════
with overview_tab:
    # Top metrics
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("📁 Jumlah Baris", f"{df.shape[0]:,}")
    c2.metric("🗂️ Jumlah Kolom", df.shape[1])
    c3.metric("❓ Missing Value", int(df.isna().sum().sum()))
    c4.metric("📎 Duplikat", int(df.duplicated().sum()))
    dead_pct = df[target_column].mean() * 100 if DEFAULT_TARGET in df.columns else 0
    c5.metric("💀 Death Rate", f"{dead_pct:.1f}%")

    st.write("")

    # Criteria table
    st.markdown("<div class='section-header'>🏅 Status Kriteria Sangat Baik</div>", unsafe_allow_html=True)
    train_acc = result["metrics"]["train_accuracy"]
    test_acc = result["metrics"]["test_accuracy"]
    criteria_data = [
        {
            "Kriteria": "Minimal 5.000 baris data",
            "Nilai": f"{df.shape[0]:,} baris",
            "Status": "✅ Lolos" if df.shape[0] >= 5000 else "❌ Belum",
        },
        {
            "Kriteria": "Akurasi Train ≥ 80%",
            "Nilai": f"{train_acc * 100:.2f}%",
            "Status": "✅ Lolos" if train_acc >= 0.80 else "❌ Belum",
        },
        {
            "Kriteria": "Akurasi Test ≥ 85%",
            "Nilai": f"{test_acc * 100:.2f}%",
            "Status": "✅ Lolos" if test_acc >= 0.85 else "❌ Belum",
        },
    ]
    st.dataframe(
        pd.DataFrame(criteria_data),
        use_container_width=True, hide_index=True,
    )
    st.caption(f"Model yang dipakai: **{selected_model_name}** · CV 5-Fold: **{result['metrics']['cv_mean']*100:.2f}% ± {result['metrics']['cv_std']*100:.2f}%**")

    st.write("")
    left, right = st.columns([1.2, 0.8])
    with left:
        st.markdown("<div class='section-header'>👁️ Preview Data (20 baris pertama)</div>", unsafe_allow_html=True)
        st.dataframe(df.head(20), use_container_width=True, height=380)
    with right:
        st.markdown("<div class='section-header'>🔍 Info Kolom</div>", unsafe_allow_html=True)
        info_df = pd.DataFrame({
            "Kolom": df.columns,
            "Tipe": df.dtypes.astype(str).values,
            "Missing": df.isna().sum().values,
            "Unik": df.nunique().values,
            "Min": df.min(numeric_only=True).reindex(df.columns).values,
            "Max": df.max(numeric_only=True).reindex(df.columns).values,
        })
        st.dataframe(info_df, use_container_width=True, height=380, hide_index=True)

    st.markdown("<div class='section-header'>📐 Statistik Deskriptif</div>", unsafe_allow_html=True)
    st.dataframe(df.describe(include="all").T.round(3), use_container_width=True)


# ══════════════════════════════════════════════
# TAB 2 — VISUALISASI
# ══════════════════════════════════════════════
with visual_tab:
    st.markdown("<div class='section-header'>📊 Distribusi Target & Korelasi</div>", unsafe_allow_html=True)

    left, right = st.columns(2)

    # Target distribution
    target_counts = df[target_column].value_counts().reset_index()
    target_counts.columns = [target_column, "Jumlah"]
    target_counts[target_column] = target_counts[target_column].map(
        lambda v: BINARY_COLUMNS.get(target_column, {}).get(v, v)
    )
    with left:
        fig = px.pie(
            target_counts,
            values="Jumlah",
            names=target_column,
            title=f"Distribusi Target: {target_column}",
            color_discrete_sequence=["#22d3ee", "#ec4899"],
            hole=0.45,
            template=PLOTLY_TEMPLATE,
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#94a3b8"),
        )
        st.plotly_chart(fig, use_container_width=True)

    # Correlation heatmap
    with right:
        numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
        if len(numeric_cols) >= 2:
            corr = df[numeric_cols].corr(numeric_only=True)
            fig, ax = plt.subplots(figsize=(8, 6))
            fig.patch.set_facecolor("#ffffff")
            ax.set_facecolor("#ffffff")
            mask = np.triu(np.ones_like(corr, dtype=bool))
            sns.heatmap(
                corr, mask=mask, annot=True, fmt=".2f", cmap="coolwarm",
                center=0, ax=ax, linewidths=0.5, linecolor="#e2e8f0",
                annot_kws={"size": 8},
            )
            ax.set_title("Heatmap Korelasi Fitur Numerik", color="#4f46e5", fontsize=12, fontweight="bold")
            ax.tick_params(colors="#334155", labelsize=8)
            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close()

    st.divider()
    st.markdown("<div class='section-header'>📈 Analisis per Fitur</div>", unsafe_allow_html=True)

    numeric_feature_options = [
        c for c in df.select_dtypes(include=np.number).columns if c != target_column
    ]
    if numeric_feature_options:
        sel_feat = st.selectbox("Pilih fitur numerik untuk analisis", numeric_feature_options, key="vis_feat")
        left2, right2 = st.columns(2)
        with left2:
            fig = px.histogram(
                df, x=sel_feat, color=target_column,
                marginal="violin",
                barmode="overlay",
                color_discrete_sequence=["#6366f1", "#ec4899"],
                title=f"Distribusi {sel_feat} per Kelas",
                template=PLOTLY_TEMPLATE,
                opacity=0.75,
            )
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8"))
            st.plotly_chart(fig, use_container_width=True)
        with right2:
            fig = px.box(
                df, x=df[target_column].map(
                    lambda v: BINARY_COLUMNS.get(target_column, {}).get(v, v)
                ),
                y=sel_feat,
                color=df[target_column].map(
                    lambda v: BINARY_COLUMNS.get(target_column, {}).get(v, v)
                ),
                color_discrete_sequence=["#22d3ee", "#ec4899"],
                title=f"Box Plot: {sel_feat} per Kelas",
                template=PLOTLY_TEMPLATE,
                points="outliers",
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8"),
                showlegend=False, xaxis_title=target_column,
            )
            st.plotly_chart(fig, use_container_width=True)

    # Scatter plot
    if len(numeric_feature_options) >= 2:
        st.divider()
        st.markdown("<div class='section-header'>🔵 Scatter Plot</div>", unsafe_allow_html=True)
        sc1, sc2 = st.columns(2)
        scatter_x = sc1.selectbox("Sumbu X", numeric_feature_options, index=0, key="sx")
        scatter_y = sc2.selectbox("Sumbu Y", numeric_feature_options, index=1, key="sy")

        df_scatter = df.copy()
        df_scatter["_kelas"] = df_scatter[target_column].map(
            lambda v: BINARY_COLUMNS.get(target_column, {}).get(v, str(v))
        )
        fig = px.scatter(
            df_scatter, x=scatter_x, y=scatter_y, color="_kelas",
            color_discrete_sequence=["#22d3ee", "#ec4899"],
            title=f"Scatter: {scatter_x} vs {scatter_y}",
            opacity=0.6, template=PLOTLY_TEMPLATE,
            trendline="lowess",
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8"),
            legend_title=target_column,
        )
        st.plotly_chart(fig, use_container_width=True)

    # Bar chart for binary categorical columns
    binary_cols_available = [c for c in BINARY_COLUMNS if c in df.columns and c != target_column]
    if binary_cols_available:
        st.divider()
        st.markdown("<div class='section-header'>🔢 Fitur Kategorikal vs Target</div>", unsafe_allow_html=True)
        n_cols = min(3, len(binary_cols_available))
        bar_cols = st.columns(n_cols)
        for i, bcol in enumerate(binary_cols_available[:6]):
            ct = df.groupby([bcol, target_column]).size().reset_index(name="count")
            ct[bcol] = ct[bcol].map(BINARY_COLUMNS.get(bcol, {}))
            ct[target_column] = ct[target_column].map(BINARY_COLUMNS.get(target_column, {}))
            fig = px.bar(
                ct, x=bcol, y="count", color=target_column,
                barmode="group",
                color_discrete_sequence=["#22d3ee", "#ec4899"],
                title=bcol.replace("_", " ").title(),
                template=PLOTLY_TEMPLATE,
            )
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8"), showlegend=(i == 0))
            bar_cols[i % n_cols].plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════
# TAB 3 — MODEL & EVALUASI
# ══════════════════════════════════════════════
with model_tab:
    st.markdown(
        f"<div class='section-header'>🤖 Model Aktif: {selected_model_name}</div>",
        unsafe_allow_html=True,
    )

    # Comparison table
    if comparison_df is not None:
        st.markdown("<div class='section-header'>📊 Perbandingan Semua Algoritma</div>", unsafe_allow_html=True)
        disp = comparison_df.copy()
        pct_cols = ["Akurasi Train", "Akurasi Test", "CV Mean", "Precision", "Recall", "F1-Score"]
        for c in pct_cols:
            disp[c] = disp[c].map(lambda v: f"{v * 100:.2f}%")
        st.dataframe(disp, use_container_width=True, hide_index=True)

        # Visual comparison
        bar_data = []
        for _, row in comparison_df.iterrows():
            bar_data.extend([
                {"Algoritma": row["Algoritma"], "Metrik": "Train Acc", "Nilai": row["Akurasi Train"]},
                {"Algoritma": row["Algoritma"], "Metrik": "Test Acc", "Nilai": row["Akurasi Test"]},
                {"Algoritma": row["Algoritma"], "Metrik": "CV Mean", "Nilai": row["CV Mean"]},
                {"Algoritma": row["Algoritma"], "Metrik": "F1-Score", "Nilai": row["F1-Score"]},
            ])
        bar_df = pd.DataFrame(bar_data)
        fig = px.bar(
            bar_df, x="Algoritma", y="Nilai", color="Metrik", barmode="group",
            title="Perbandingan Performa Semua Algoritma",
            color_discrete_sequence=CHART_COLORS,
            template=PLOTLY_TEMPLATE,
            text_auto=".2%",
        )
        fig.update_traces(textfont_size=9)
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#94a3b8"),
            yaxis=dict(tickformat=".0%"),
        )
        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Metric cards for selected model
    st.markdown("<div class='section-header'>📈 Metrik Model Terpilih</div>", unsafe_allow_html=True)
    render_metric_cards(result["metrics"], selected_model_name)

    cv_mean = result["metrics"]["cv_mean"]
    cv_std = result["metrics"]["cv_std"]
    st.caption(f"🔄 Cross-Validation (5-Fold Stratified): **{cv_mean*100:.2f}% ± {cv_std*100:.2f}%**")

    # Status banner
    train_ok = result["metrics"]["train_accuracy"] >= 0.80
    test_ok = result["metrics"]["test_accuracy"] >= 0.85
    if train_ok and test_ok:
        st.success("✅ Model memenuhi **semua** kriteria Sangat Baik: Akurasi Train ≥ 80% dan Test ≥ 85%!")
    elif train_ok:
        st.warning("⚠️ Akurasi Train ≥ 80% terpenuhi, namun Akurasi Test belum mencapai 85%. Coba algoritma lain atau ubah random state.")
    elif test_ok:
        st.warning("⚠️ Akurasi Test ≥ 85% terpenuhi, namun Akurasi Train belum mencapai 80%.")
    else:
        st.error("❌ Model belum memenuhi kriteria. Coba ubah algoritma, random state, atau fitur.")

    st.divider()

    # Confusion matrix + Classification report
    col_cm, col_cr = st.columns([0.9, 1.1])
    with col_cm:
        st.markdown("<div class='section-header'>🎯 Confusion Matrix</div>", unsafe_allow_html=True)
        render_confusion_matrix(result["y_test"], result["y_test_pred"], target_column)
    with col_cr:
        st.markdown("<div class='section-header'>📄 Classification Report</div>", unsafe_allow_html=True)
        report = classification_report(
            result["y_test"], result["y_test_pred"],
            zero_division=0, output_dict=True,
        )
        report_df = pd.DataFrame(report).T.round(4)
        st.dataframe(report_df, use_container_width=True)

    # ROC Curve
    st.markdown("<div class='section-header'>📉 ROC Curve</div>", unsafe_allow_html=True)
    render_roc_curve(result, target_column)

    # Feature Importance
    st.markdown("<div class='section-header'>🔑 Feature Importance</div>", unsafe_allow_html=True)
    render_feature_importance(result, selected_model_name, feature_columns)

    # Download
    st.divider()
    csv_bytes = make_downloadable_predictions(result, target_column)
    st.download_button(
        "⬇️ Download Hasil Prediksi Test (CSV)",
        data=csv_bytes,
        file_name="hasil_prediksi_test.csv",
        mime="text/csv",
        type="primary",
    )


# ══════════════════════════════════════════════
# TAB 4 — PREDIKSI
# ══════════════════════════════════════════════
with predict_tab:
    st.info(f"ℹ️ Menggunakan model: **{selected_model_name}**")
    render_prediction_form(df, result, feature_columns, target_column)
