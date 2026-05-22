import streamlit as st
import pandas as pd
from datetime import datetime

# Настройка страницы
st.set_page_config(page_title="Мониторинг ИИ", layout="wide")

# ==================== ФИКСИРОВАННЫЕ ДАННЫЕ ИЗ ДИПЛОМА ====================
DEFAULT_DATA = {
    'p1': 50.0, 'p2': 70.0, 'p3': 80.0,
    'n_ii': 98000.0, 'n_total': 1010000.0,
    'inv1': 35.0, 'inv2': 28.0, 'inv3': 17.0, 'inv4': 20.0,
    's1': 30.0, 's2': 45.0, 's3': 75.0,
    'g_ii': 15000.0, 'g_total': 300000.0,
    'e': 36.5, 't': 45.0,
    'w1': 0.50, 'w2': 0.25, 'w3': 0.10, 'w4': 0.15,
    's1_score': 0.85, 's2_score': 0.75, 's3_score': 0.70, 's4_score': 0.65,
    'p_risk1': 0.6, 'i_risk1': 0.8,
    'p_risk2': 0.5, 'i_risk2': 0.9,
    'p_risk3': 0.5, 'i_risk3': 0.8,
    'p_risk4': 0.4, 'i_risk4': 0.8,
    'p_risk5': 0.3, 'i_risk5': 0.9
}

# ==================== ФУНКЦИИ РАСЧЁТА ====================
def calculate(data):
    total_power = data['p1'] + data['p2'] + data['p3']
    percent_ai = round((data['n_ii'] / data['n_total']) * 100, 1) if data['n_total'] > 0 else 0
    total_invest = data['inv1'] + data['inv2'] + data['inv3'] + data['inv4']
    total_spec = data['s1'] + data['s2'] + data['s3']
    percent_gov = round((data['g_ii'] / data['g_total']) * 100, 1) if data['g_total'] > 0 else 0
    budget_eff = round(data['t'] / data['e'], 2) if data['e'] > 0 else 0
    
    w = [data['w1'], data['w2'], data['w3'], data['w4']]
    s = [data['s1_score'], data['s2_score'], data['s3_score'], data['s4_score']]
    ie = round(w[0]*s[0] + w[1]*s[1] + w[2]*s[2] + w[3]*s[3], 2)
    
    r1 = round(data['p_risk1'] * data['i_risk1'], 2)
    r2 = round(data['p_risk2'] * data['i_risk2'], 2)
    r3 = round(data['p_risk3'] * data['i_risk3'], 2)
    r4 = round(data['p_risk4'] * data['i_risk4'], 2)
    r5 = round(data['p_risk5'] * data['i_risk5'], 2)
    
    if ie >= 0.8:
        level = "ОЧЕНЬ ВЫСОКИЙ"
    elif ie >= 0.6:
        level = "ВЫСОКИЙ"
    elif ie >= 0.4:
        level = "СРЕДНИЙ"
    else:
        level = "НИЗКИЙ"
    
    return {
        'total_power': int(total_power),
        'percent_ai': percent_ai,
        'total_invest': int(total_invest),
        'total_spec': int(total_spec),
        'percent_gov': percent_gov,
        'budget_eff': budget_eff,
        'ie': ie,
        'level': level,
        'risks': [r1, r2, r3, r4, r5]
    }

# ==================== ПРОВЕРКА ПАРОЛЯ ====================
def check_password():
    if st.session_state.get("authenticated", False):
        return True
    
    password = st.sidebar.text_input("🔐 Введите пароль для управления данными:", type="password")
    if password == "admin123":
        st.session_state.authenticated = True
        st.sidebar.success("✅ Режим управления активирован")
        return True
    elif password:
        st.sidebar.error("❌ Неверный пароль. Доступ только для просмотра.")
    return False

# ==================== ЗАГОЛОВОК ====================
st.title("📊 Мониторинг государственной политики в сфере искусственного интеллекта")
st.markdown("---")

# ==================== ПРОВЕРКА РЕЖИМА ====================
is_admin = check_password()

# ==================== БОКОВАЯ ПАНЕЛЬ ====================
st.sidebar.header("📝 Исходные данные")

if is_admin:
    st.sidebar.info("🔓 **Режим управления** — вы можете менять все параметры")
    
    st.sidebar.subheader("🏭 Мощность ЦОД (Пфлопс)")
    p1 = st.sidebar.number_input("ЦОД №1", value=float(DEFAULT_DATA['p1']), step=5.0, key="p1")
    p2 = st.sidebar.number_input("ЦОД №2", value=float(DEFAULT_DATA['p2']), step=5.0, key="p2")
    p3 = st.sidebar.number_input("ЦОД №3", value=float(DEFAULT_DATA['p3']), step=5.0, key="p3")
    
    st.sidebar.subheader("🏢 Компании")
    n_ii = st.sidebar.number_input("Компании, использующие ИИ", value=float(DEFAULT_DATA['n_ii']), step=1000.0, key="n_ii")
    n_total = st.sidebar.number_input("Всего компаний", value=float(DEFAULT_DATA['n_total']), step=10000.0, key="n_total")
    
    st.sidebar.subheader("💰 Частные инвестиции (млрд руб.)")
    inv1 = st.sidebar.number_input("Инвестор №1", value=float(DEFAULT_DATA['inv1']), step=5.0, key="inv1")
    inv2 = st.sidebar.number_input("Инвестор №2", value=float(DEFAULT_DATA['inv2']), step=5.0, key="inv2")
    inv3 = st.sidebar.number_input("Инвестор №3", value=float(DEFAULT_DATA['inv3']), step=5.0, key="inv3")
    inv4 = st.sidebar.number_input("Инвестор №4", value=float(DEFAULT_DATA['inv4']), step=5.0, key="inv4")
    
    st.sidebar.subheader("👨‍💻 ИИ-специалисты (тыс. чел.)")
    s1 = st.sidebar.number_input("Организация №1", value=float(DEFAULT_DATA['s1']), step=5.0, key="s1")
    s2 = st.sidebar.number_input("Организация №2", value=float(DEFAULT_DATA['s2']), step=5.0, key="s2")
    s3 = st.sidebar.number_input("Организация №3", value=float(DEFAULT_DATA['s3']), step=5.0, key="s3")
    
    st.sidebar.subheader("👨‍🏫 Госслужащие")
    g_ii = st.sidebar.number_input("Обученные", value=float(DEFAULT_DATA['g_ii']), step=1000.0, key="g_ii")
    g_total = st.sidebar.number_input("Всего", value=float(DEFAULT_DATA['g_total']), step=10000.0, key="g_total")
    
    st.sidebar.subheader("💰 Бюджет и налоги (млрд руб.)")
    e = st.sidebar.number_input("Расходы бюджета", value=float(DEFAULT_DATA['e']), step=5.0, key="e")
    t = st.sidebar.number_input("Налоговые поступления", value=float(DEFAULT_DATA['t']), step=5.0, key="t")
    
    st.sidebar.subheader("⚖️ Весовые коэффициенты")
    w1 = st.sidebar.slider("Институциональный", 0.0, 1.0, DEFAULT_DATA['w1'], 0.05, key="w1")
    w2 = st.sidebar.slider("Технологический", 0.0, 1.0, DEFAULT_DATA['w2'], 0.05, key="w2")
    w3 = st.sidebar.slider("Экономический", 0.0, 1.0, DEFAULT_DATA['w3'], 0.05, key="w3")
    w4 = st.sidebar.slider("Социальный", 0.0, 1.0, DEFAULT_DATA['w4'], 0.05, key="w4")
    
    st.sidebar.subheader("📊 Баллы критериев (0-1)")
    s1_score = st.sidebar.slider("Институциональный балл", 0.0, 1.0, DEFAULT_DATA['s1_score'], 0.05, key="s1_score")
    s2_score = st.sidebar.slider("Технологический балл", 0.0, 1.0, DEFAULT_DATA['s2_score'], 0.05, key="s2_score")
    s3_score = st.sidebar.slider("Экономический балл", 0.0, 1.0, DEFAULT_DATA['s3_score'], 0.05, key="s3_score")
    s4_score = st.sidebar.slider("Социальный балл", 0.0, 1.0, DEFAULT_DATA['s4_score'], 0.05, key="s4_score")
    
    st.sidebar.subheader("⚠️ Риски (вероятность × влияние)")
    p_risk1 = st.sidebar.slider("Кадровый риск (вероятность)", 0.0, 1.0, DEFAULT_DATA['p_risk1'], 0.05, key="p_risk1")
    i_risk1 = st.sidebar.slider("Кадровый риск (влияние)", 0.0, 1.0, DEFAULT_DATA['i_risk1'], 0.05, key="i_risk1")
    p_risk2 = st.sidebar.slider("Затягивание закона (вероятность)", 0.0, 1.0, DEFAULT_DATA['p_risk2'], 0.05, key="p_risk2")
    i_risk2 = st.sidebar.slider("Затягивание закона (влияние)", 0.0, 1.0, DEFAULT_DATA['i_risk2'], 0.05, key="i_risk2")
    p_risk3 = st.sidebar.slider("Технологический риск (вероятность)", 0.0, 1.0, DEFAULT_DATA['p_risk3'], 0.05, key="p_risk3")
    i_risk3 = st.sidebar.slider("Технологический риск (влияние)", 0.0, 1.0, DEFAULT_DATA['i_risk3'], 0.05, key="i_risk3")
    p_risk4 = st.sidebar.slider("Избыточное регулирование (вероятность)", 0.0, 1.0, DEFAULT_DATA['p_risk4'], 0.05, key="p_risk4")
    i_risk4 = st.sidebar.slider("Избыточное регулирование (влияние)", 0.0, 1.0, DEFAULT_DATA['i_risk4'], 0.05, key="i_risk4")
    p_risk5 = st.sidebar.slider("Недофинансирование (вероятность)", 0.0, 1.0, DEFAULT_DATA['p_risk5'], 0.05, key="p_risk5")
    i_risk5 = st.sidebar.slider("Недофинансирование (влияние)", 0.0, 1.0, DEFAULT_DATA['i_risk5'], 0.05, key="i_risk5")
    
    input_data = {
        'p1': p1, 'p2': p2, 'p3': p3,
        'n_ii': n_ii, 'n_total': n_total,
        'inv1': inv1, 'inv2': inv2, 'inv3': inv3, 'inv4': inv4,
        's1': s1, 's2': s2, 's3': s3,
        'g_ii': g_ii, 'g_total': g_total,
        'e': e, 't': t,
        'w1': w1, 'w2': w2, 'w3': w3, 'w4': w4,
        's1_score': s1_score, 's2_score': s2_score, 's3_score': s3_score, 's4_score': s4_score,
        'p_risk1': p_risk1, 'i_risk1': i_risk1,
        'p_risk2': p_risk2, 'i_risk2': i_risk2,
        'p_risk3': p_risk3, 'i_risk3': i_risk3,
        'p_risk4': p_risk4, 'i_risk4': i_risk4,
        'p_risk5': p_risk5, 'i_risk5': i_risk5
    }
else:
    st.sidebar.info("🔒 **Режим просмотра** — данные зафиксированы по состоянию на 2026 год")
    st.sidebar.caption("Для изменения данных введите пароль администратора")
    input_data = DEFAULT_DATA.copy()

# ==================== РАСЧЁТ ====================
results = calculate(input_data)

# ==================== ВЫВОД РЕЗУЛЬТАТОВ ====================
st.header("📈 Результаты расчёта")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Индикаторы")
    st.metric("Мощность ЦОД", f"{results['total_power']} Пфлопс")
    st.metric("Доля организаций, использующих ИИ", f"{results['percent_ai']}%")
    st.metric("Частные инвестиции", f"{results['total_invest']} млрд руб.")
    st.metric("Численность ИИ-специалистов", f"{results['total_spec']} тыс. чел.")

with col2:
    st.subheader("📊 Индикаторы")
    st.metric("Обученные госслужащие", f"{results['percent_gov']}%")
    st.metric("Бюджетная эффективность", f"{results['budget_eff']}")
    st.metric("Интегральная оценка IE", f"{results['ie']}")
    st.metric("Уровень эффективности", results['level'])

st.markdown("---")

st.subheader("⚠️ Оценка рисков")
risk_names = ["Кадровый риск", "Риск затягивания закона", "Технологический риск", 
              "Риск избыточного регулирования", "Риск недофинансирования"]
risk_cols = st.columns(5)
for i, (name, value) in enumerate(zip(risk_names, results['risks'])):
    with risk_cols[i]:
        color = "🔴" if value > 0.4 else "🟡" if value > 0.25 else "🟢"
        st.metric(name, f"{color} R = {value}")

st.markdown("---")

# ==================== ТАБЛИЦА РИСКОВ ====================
st.subheader("📋 Интерпретация рисков")
risk_data = pd.DataFrame({
    "Риск": risk_names,
    "Оценка R": results['risks'],
    "Уровень": ["Высокий" if r > 0.4 else "Средний" if r > 0.25 else "Низкий" for r in results['risks']],
    "Необходимые действия": [
        "Немедленное реагирование" if r > 0.4 else "Разработка мер" if r > 0.25 else "Мониторинг"
        for r in results['risks']
    ]
})
st.dataframe(risk_data, use_container_width=True)

st.markdown("---")
st.subheader("💡 Вывод")
st.info(f"Интегральная оценка эффективности государственной политики в сфере ИИ составляет **{results['ie']}**, что соответствует **{results['level']}** уровню. Наиболее критичные риски требуют немедленного реагирования.")

# ==================== КНОПКА СОХРАНЕНИЯ ====================
if is_admin:
    if st.button("💾 Сохранить текущие результаты в Excel"):
        df_indicators = pd.DataFrame({
            'Показатель': ['Мощность ЦОД', 'Доля организаций, использующих ИИ', 'Частные инвестиции',
                           'Численность ИИ-специалистов', 'Обученные госслужащие', 'Бюджетная эффективность',
                           'Интегральная оценка IE'],
            'Значение': [results['total_power'], results['percent_ai'], results['total_invest'],
                         results['total_spec'], results['percent_gov'], results['budget_eff'], results['ie']]
        })
        df_risks = pd.DataFrame({
            'Риск': risk_names,
            'Оценка R': results['risks']
        })
        with pd.ExcelWriter('results_web.xlsx', engine='openpyxl') as writer:
            df_indicators.to_excel(writer, sheet_name='Индикаторы', index=False)
            df_risks.to_excel(writer, sheet_name='Риски', index=False)
        st.success("✅ Результаты сохранены в 'results_web.xlsx'")
else:
    st.caption("🔒 Для сохранения результатов в Excel необходимо войти в режим управления")

st.markdown("---")
st.caption(f"📅 Дата расчёта: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
st.caption("🔐 Режим управления: введите пароль **admin123** в левой панели")