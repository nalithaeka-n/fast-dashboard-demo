import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="FAST Receipt Dataset Dashboard",
    page_icon="🧾",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
OUTPUTS_DIR = BASE_DIR / "outputs"
DOCS_DIR = BASE_DIR / "docs"

AUDIT_PATH = OUTPUTS_DIR / "dataset_audit_for_ai_engineer.csv"
KEYWORD_PATH = OUTPUTS_DIR / "eda_top_ocr_keywords.csv"
CATEGORY_TAXONOMY_PATH = DOCS_DIR / "category_taxonomy.md"


st.markdown(
    """
    <style>
    .main {
        background-color: #f7f8fb;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .hero-card {
        background: linear-gradient(135deg, #111827 0%, #1f2937 45%, #374151 100%);
        padding: 28px;
        border-radius: 22px;
        color: white;
        margin-bottom: 24px;
        box-shadow: 0px 10px 28px rgba(17, 24, 39, 0.18);
    }

    .hero-title {
        font-size: 34px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        font-size: 16px;
        color: #d1d5db;
        line-height: 1.6;
    }

    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 18px;
        border: 1px solid #e5e7eb;
        box-shadow: 0px 6px 18px rgba(15, 23, 42, 0.06);
    }

    .metric-label {
        font-size: 13px;
        color: #6b7280;
        margin-bottom: 6px;
    }

    .metric-value {
        font-size: 28px;
        font-weight: 800;
        color: #111827;
    }

    .metric-note {
        font-size: 12px;
        color: #9ca3af;
        margin-top: 4px;
    }

    .section-card {
        background-color: white;
        padding: 22px;
        border-radius: 18px;
        border: 1px solid #e5e7eb;
        box-shadow: 0px 6px 18px rgba(15, 23, 42, 0.05);
        margin-bottom: 18px;
    }

    .section-title {
        font-size: 22px;
        font-weight: 750;
        color: #111827;
        margin-bottom: 8px;
    }

    .section-desc {
        font-size: 14px;
        color: #6b7280;
        margin-bottom: 12px;
    }

    div[data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: 800;
    }
    </style>
    """,
    unsafe_allow_html=True
)


@st.cache_data
def load_data():
    audit_df = pd.read_csv(AUDIT_PATH)
    keyword_df = pd.read_csv(KEYWORD_PATH)

    if "label" in audit_df.columns:
        audit_df["label"] = audit_df["label"].fillna("").astype(str)

    if "ocr_text_length" not in audit_df.columns and "label" in audit_df.columns:
        audit_df["ocr_text_length"] = audit_df["label"].str.len()

    if "ocr_word_count" not in audit_df.columns and "label" in audit_df.columns:
        audit_df["ocr_word_count"] = audit_df["label"].apply(lambda text: len(str(text).split()))

    return audit_df, keyword_df


def make_count_df(df, column):
    temp = df[column].value_counts().reset_index()
    temp.columns = [column, "count"]
    return temp


def render_metric_card(label, value, note=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def safe_percentage(part, total):
    if total == 0:
        return 0
    return round((part / total) * 100, 2)


try:
    audit_df, keyword_df = load_data()
except FileNotFoundError as error:
    st.error(f"File tidak ditemukan: {error}")
    st.stop()


st.markdown(
    """
    <div class="hero-card">
        <div class="hero-title">FAST Receipt Detection Dashboard</div>
        <div class="hero-subtitle">
            Dashboard Data Science untuk validasi, audit, EDA, dan rekomendasi penggunaan dataset
            <b>struk_belanja_merged.csv</b> sebelum digunakan pada model deteksi struk belanja.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


st.sidebar.title("Dashboard Filter")

audit_categories = sorted(audit_df["audit_category"].dropna().unique()) if "audit_category" in audit_df.columns else []
usage_statuses = sorted(audit_df["ai_usage_status"].dropna().unique()) if "ai_usage_status" in audit_df.columns else []

selected_categories = st.sidebar.multiselect(
    "Pilih audit category",
    options=audit_categories,
    default=audit_categories
)

selected_usage_status = st.sidebar.multiselect(
    "Pilih AI usage status",
    options=usage_statuses,
    default=usage_statuses
)

if "ocr_text_length" in audit_df.columns:
    min_len = int(audit_df["ocr_text_length"].min())
    max_len = int(audit_df["ocr_text_length"].max())
else:
    min_len = 0
    max_len = 0

ocr_range = st.sidebar.slider(
    "Rentang panjang OCR",
    min_value=min_len,
    max_value=max_len,
    value=(min_len, max_len)
)

search_text = st.sidebar.text_input(
    "Cari keyword pada OCR",
    placeholder="contoh: total, cash, alfamart"
)

filtered_df = audit_df.copy()

if selected_categories:
    filtered_df = filtered_df[filtered_df["audit_category"].isin(selected_categories)]

if selected_usage_status:
    filtered_df = filtered_df[filtered_df["ai_usage_status"].isin(selected_usage_status)]

if "ocr_text_length" in filtered_df.columns:
    filtered_df = filtered_df[
        (filtered_df["ocr_text_length"] >= ocr_range[0]) &
        (filtered_df["ocr_text_length"] <= ocr_range[1])
    ]

if search_text.strip() and "label" in filtered_df.columns:
    filtered_df = filtered_df[
        filtered_df["label"].str.contains(search_text.strip(), case=False, na=False)
    ]


total_data = len(audit_df)
filtered_total = len(filtered_df)
usable_count = (filtered_df["ai_usage_status"] == "usable_for_detection").sum() if "ai_usage_status" in filtered_df.columns else 0
need_check_count = (filtered_df["ai_usage_status"] == "usable_for_detection_need_image_check").sum() if "ai_usage_status" in filtered_df.columns else 0
duplicate_count = (filtered_df["ai_usage_status"] == "check_duplicate_before_use").sum() if "ai_usage_status" in filtered_df.columns else 0

usable_pct = safe_percentage(usable_count, filtered_total)


st.markdown("### Dataset Overview")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    render_metric_card("Total Data", f"{total_data:,}", "Seluruh data audit")

with col2:
    render_metric_card("Filtered Data", f"{filtered_total:,}", "Data setelah filter")

with col3:
    render_metric_card("Usable", f"{usable_count:,}", f"{usable_pct}% dari filtered data")

with col4:
    render_metric_card("Need Check", f"{need_check_count:,}", "Perlu cek visual")

with col5:
    render_metric_card("Duplicate Check", f"{duplicate_count:,}", "Cek sebelum split")


tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Audit Overview",
        "OCR Analysis",
        "Keyword Insight",
        "Data Explorer",
        "Taxonomy"
    ]
)


with tab1:
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">Audit Category dan AI Usage Status</div>
            <div class="section-desc">
                Bagian ini menunjukkan distribusi kualitas dataset berdasarkan kategori audit dan rekomendasi penggunaan untuk AI Engineer.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col_left, col_right = st.columns(2)

    with col_left:
        audit_category_counts = make_count_df(filtered_df, "audit_category")

        fig_audit = px.bar(
            audit_category_counts,
            x="count",
            y="audit_category",
            orientation="h",
            title="Audit Category Distribution",
            text="count"
        )
        fig_audit.update_layout(
            height=430,
            yaxis_title="Audit Category",
            xaxis_title="Jumlah Data",
            title_x=0.02
        )
        st.plotly_chart(fig_audit, use_container_width=True)

    with col_right:
        ai_usage_counts = make_count_df(filtered_df, "ai_usage_status")

        fig_usage = px.pie(
            ai_usage_counts,
            names="ai_usage_status",
            values="count",
            title="AI Usage Status"
        )
        fig_usage.update_traces(textposition="inside", textinfo="percent+label")
        fig_usage.update_layout(height=430, title_x=0.02)
        st.plotly_chart(fig_usage, use_container_width=True)

    st.markdown("#### Audit Table")
    st.dataframe(
        audit_category_counts,
        use_container_width=True,
        hide_index=True
    )


with tab2:
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">OCR Text Length Analysis</div>
            <div class="section-desc">
                Analisis ini digunakan untuk mengevaluasi karakteristik panjang teks OCR sebagai metadata kualitas data.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col_left, col_right = st.columns([2, 1])

    with col_left:
        fig_hist = px.histogram(
            filtered_df,
            x="ocr_text_length",
            nbins=35,
            title="Distribusi Panjang Teks OCR"
        )
        fig_hist.update_layout(
            height=420,
            xaxis_title="Jumlah Karakter",
            yaxis_title="Jumlah Data",
            title_x=0.02
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with col_right:
        ocr_stats = filtered_df[["ocr_text_length", "ocr_word_count"]].describe().round(2)
        st.markdown("#### OCR Statistics")
        st.dataframe(ocr_stats, use_container_width=True)

    if "is_ocr_too_short" in filtered_df.columns:
        short_ocr_df = filtered_df[filtered_df["is_ocr_too_short"] == True]
        with st.expander("Lihat sample OCR terlalu pendek"):
            sample_cols = [
                col for col in [
                    "filename",
                    "ocr_text_length",
                    "ocr_word_count",
                    "audit_category",
                    "ai_usage_status",
                    "label"
                ]
                if col in short_ocr_df.columns
            ]
            st.dataframe(short_ocr_df[sample_cols].head(30), use_container_width=True)


with tab3:
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">Top OCR Keyword Insight</div>
            <div class="section-desc">
                Bagian ini menampilkan kata yang paling sering muncul pada hasil OCR untuk memahami pola umum isi struk.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    top_n = st.slider("Jumlah top keyword yang ditampilkan", 5, 50, 20)

    top_keyword_df = keyword_df.head(top_n).copy()

    fig_keyword = px.bar(
        top_keyword_df.sort_values("count", ascending=True),
        x="count",
        y="keyword",
        orientation="h",
        title=f"Top {top_n} OCR Keywords",
        text="count"
    )
    fig_keyword.update_layout(
        height=600,
        xaxis_title="Frekuensi",
        yaxis_title="Keyword",
        title_x=0.02
    )
    st.plotly_chart(fig_keyword, use_container_width=True)

    st.dataframe(top_keyword_df, use_container_width=True, hide_index=True)


with tab4:
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">Filtered Data Explorer</div>
            <div class="section-desc">
                Gunakan bagian ini untuk mengecek data hasil filter, melihat sample OCR, dan mengunduh data yang sedang aktif di dashboard.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    preview_columns = [
        col for col in [
            "filename",
            "class_name",
            "audit_category",
            "ai_usage_status",
            "ocr_text_length",
            "ocr_word_count",
            "label"
        ]
        if col in filtered_df.columns
    ]

    st.dataframe(
        filtered_df[preview_columns],
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download filtered data as CSV",
        data=csv_data,
        file_name="filtered_dataset_audit.csv",
        mime="text/csv"
    )


with tab5:
    st.markdown(
        """
        <div class="section-card">
            <div class="section-title">Category Taxonomy Preview</div>
            <div class="section-desc">
                Taxonomy ini merupakan rancangan awal kategori pengeluaran untuk membantu proses automatic categorization pada tahap AI Engineer.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if CATEGORY_TAXONOMY_PATH.exists():
        with open(CATEGORY_TAXONOMY_PATH, "r", encoding="utf-8") as file:
            category_taxonomy_text = file.read()

        st.markdown(category_taxonomy_text)
    else:
        st.warning("File category_taxonomy.md tidak ditemukan.")


st.markdown("### Final Recommendation")

st.success(
    """
    Dataset dapat digunakan sebagai reference dataset untuk kebutuhan model deteksi struk belanja.
    Prioritaskan data dengan status usable_for_detection. Data yang membutuhkan image check tetap dapat digunakan,
    tetapi perlu validasi visual sebelum proses final. Duplicate filename perlu diperiksa untuk menghindari data leakage.
    """
)