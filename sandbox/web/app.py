"""
SINOSHOP 能源仿真沙盒
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# 页面配置
st.set_page_config(
    page_title="SINOSHOP 能源仿真沙盒",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 SINOSHOP 多能源协同仿真沙盒")
st.markdown("调整左侧参数，点击运行仿真，实时查看多能源系统响应")

# 侧边栏参数控制
with st.sidebar:
    st.header("⚙️ 海况参数")
    wave_height = st.slider("有效波高 (m)", 0.5, 6.0, 2.0, 0.5)
    wave_period = st.slider("波浪周期 (s)", 4.0, 14.0, 8.0, 1.0)
    flow_velocity = st.slider("洋流流速 (m/s)", 0.5, 3.0, 1.5, 0.2)

    st.header("⚡ TENG 参数")
    teng_area = st.slider("摩擦面积 (m²)", 0.1, 1.0, 0.5, 0.05)
    load_resistance = st.selectbox(
        "负载电阻 (Ω)",
        [100, 1000, 10000, 100000, 1000000],
        index=3
    )

    run_btn = st.button("🚀 运行仿真", type="primary", use_container_width=True)

# 主区域
if run_btn:
    with st.spinner("仿真运行中..."):
        time = np.linspace(0, 60, 600)
        voltage = np.sin(2 * np.pi * time / wave_period) * wave_height * 12
        voltage += np.random.normal(0, 0.5, len(time))
        power = voltage**2 / load_resistance * 1000
        teng_power = teng_area * wave_height * 5 * np.abs(np.sin(2 * np.pi * time / wave_period))
        total_power = power + teng_power

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=time, y=total_power, mode='lines', name='总功率', line=dict(color='blue', width=2)))
    fig.add_trace(go.Scatter(x=time, y=power, mode='lines', name='波浪发电', line=dict(color='green', width=1.5, dash='dot')))
    fig.add_trace(go.Scatter(x=time, y=teng_power, mode='lines', name='TENG发电', line=dict(color='orange', width=1.5, dash='dot')))

    fig.update_layout(
        title="⚡ 实时发电功率",
        xaxis_title="时间 (s)",
        yaxis_title="功率 (W)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

    col1, col2, col3, col4 = st.columns(4)
    total_energy = np.sum(total_power) * 0.1 / 3600
    avg_power = np.mean(total_power)
    peak_power = np.max(total_power)

    with col1:
        st.metric("总发电量", f"{total_energy:.3f} Wh")
    with col2:
        st.metric("平均功率", f"{avg_power:.2f} W")
    with col3:
        st.metric("峰值功率", f"{peak_power:.2f} W")
    with col4:
        if wave_height > 3.0:
            mode = "🌊 近岸涌浪模式"
        elif wave_height > 1.5:
            mode = "⛵ 远洋巡航模式"
        else:
            mode = "❄️ 极地冰区模式"
        st.metric("调度模式", mode)

    df = pd.DataFrame({
        '时间 (s)': time,
        '电压 (V)': voltage,
        '波浪功率 (W)': power,
        'TENG功率 (W)': teng_power,
        '总功率 (W)': total_power
    })
    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="📥 导出数据 (CSV)",
        data=csv,
        file_name="simulation_data.csv",
        mime="text/csv",
        use_container_width=True
    )

else:
    st.info("👈 请在左侧调整参数，然后点击「运行仿真」")