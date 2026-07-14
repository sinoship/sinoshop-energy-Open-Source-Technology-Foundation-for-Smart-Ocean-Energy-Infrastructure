\"\"\"
多能融合调度算法
\"\"\"

class TriEnergyDispatch:
    def __init__(self):
        self.modes = ['ocean_cruise', 'nearshore_surge', 'polar_ice']

    def dispatch(self, load_mw=50.0, sea_state=None, storage_soc=80.0):
        \"\"\"
        根据负载、海况和储能状态分配各能源出力
        
        Args:
            load_mw: 当前负载 (MW)
            sea_state: 海况参数 {'sig_wave_height': float, 'ice_cover': float}
            storage_soc: 储能系统荷电状态 (%)
        
        Returns:
            dict: 各能源功率分配
            str: 运行模式
        \"\"\"
        if sea_state is None:
            sea_state = {'sig_wave_height': 2.0, 'ice_cover': 0.0}

        # 简化调度逻辑
        if sea_state['sig_wave_height'] > 3.0:
            mode = 'nearshore_surge'
            p_ref = {'turbine': 20.0, 'wave': 25.0, 'teng': 5.0}
        elif sea_state['ice_cover'] > 30.0:
            mode = 'polar_ice'
            p_ref = {'turbine': 35.0, 'wave': 10.0, 'teng': 5.0}
        else:
            mode = 'ocean_cruise'
            p_ref = {'turbine': 35.0, 'wave': 10.0, 'teng': 5.0}

        return p_ref, mode
