"""
粤拼查询网页应用
Jyutping Lookup Web App (简化版)
"""

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# 常用粤语字粤拼对照表
JYUTPING_DICT = {
    # 问候
    '你': 'nei5', '好': 'hou2', '早': 'zou2', '晨': 'san4',
    '午': 'ng5', '安': 'on1', '晚': 'maan5',
    
    # 感谢/道歉
    '多': 'do1', '谢': 'ze6', '唔': 'm4', '该': 'goi1',
    '对': 'deoi3', '唔住': 'm4 zyu6', '住': 'zyu6',
    
    # 常用词
    '食': 'sik6', '饭': 'faan6', '饮': 'jam2', '茶': 'caa4',
    '水': 'seoi2', '酒': 'zau2', '肉': 'juk6', '鸡': 'gai1',
    '鱼': 'jyu2', '菜': 'coi3', '面': 'min6', '粥': 'zuk1',
    
    # 数字
    '一': 'jat1', '二': 'ji6', '三': 'saam1', '四': 'sei3',
    '五': 'ng5', '六': 'luk6', '七': 'cat1', '八': 'baat3',
    '九': 'gau2', '十': 'sap6', '百': 'baak3', '千': 'cin1',
    '万': 'maan6', '零': 'ling4',
    
    # 人称
    '我': 'ngo5', '佢': 'keoi5', '他': 'taa1', '她': 'taa1',
    '我哋': 'ngo5 dei6', '你哋': 'nei5 dei6', '佢哋': 'keoi5 dei6',
    '哋': 'dei6', '嘅': 'ge3', '啲': 'di1',
    
    # 动作
    '去': 'heoi3', '来': 'lai4', '嚟': 'lai4', '行': 'haang4',
    '走': 'zau2', '跑': 'paau2', '坐': 'co5', '企': 'kei5',
    '睇': 'tai2', '看': 'hon3', '听': 'teng1', '讲': 'gong2',
    '话': 'waa6', '说': 'syut3', '写': 'se2', '读': 'duk6',
    '学': 'hok6', '做': 'zou6', '买': 'maai5', '卖': 'maai6',
    '俾': 'bei2', '要': 'jiu3', '想': 'soeng2', '爱': 'oi3',
    '中意': 'zung1 ji3', '钟意': 'zung1 ji3',
    
    # 形容词
    '大': 'daai6', '小': 'siu2', '细': 'sai3', '长': 'coeng4',
    '短': 'dyun2', '高': 'gou1', '矮': 'ai2', '肥': 'fei4',
    '瘦': 'sau3', '快': 'faai3', '慢': 'maan6', '靓': 'leng3',
    '美': 'mei5', '丑': 'cau2', '新': 'san1', '旧': 'gau6',
    '冷': 'laang5', '热': 'jit6', '冻': 'dung3',
    
    # 地方
    '香': 'hoeng1', '港': 'gong2', '广': 'gwong2', '东': 'dung1',
    '州': 'zau1', '深': 'sam1', '圳': 'zan3', '澳': 'ou3',
    '门': 'mun4', '中': 'zung1', '国': 'gwok3', '台': 'toi4',
    '湾': 'waan1',
    
    # 时间
    '今': 'gam1', '日': 'jat6', '天': 'tin1', '明': 'ming4',
    '昨': 'zok3', '琴': 'kam4', '年': 'nin4', '月': 'jyut6',
    '星': 'sing1', '期': 'kei4', '礼': 'lai5', '拜': 'baai3',
    '点': 'dim2', '钟': 'zung1', '分': 'fan1', '秒': 'miu5',
    '而家': 'ji4 gaa1', '家': 'gaa1', '而': 'ji4',
    
    # 方位
    '上': 'soeng5', '下': 'haa6', '左': 'zo2', '右': 'jau6',
    '前': 'cin4', '后': 'hau6', '里': 'leoi5', '入': 'jap6',
    '出': 'ceot1', '边': 'bin1', '度': 'dou6', '处': 'cyu3',
    
    # 疑问
    '咩': 'me1', '乜': 'mat1', '嘢': 'je5', '边个': 'bin1 go3',
    '几': 'gei2', '点解': 'dim2 gaai2', '解': 'gaai2',
    '系': 'hai6', '唔系': 'm4 hai6', '有': 'jau5', '冇': 'mou5',
    
    # 语气词
    '啊': 'aa1', '呀': 'aa1', '啦': 'laa1', '喇': 'laa3',
    '噃': 'bo3', '嘞': 'laak3', '咯': 'lok3', '嗱': 'naa4',
    '喎': 'wo3', '咋': 'zaa3', '嘛': 'maa3', '吖': 'aa1',
    '呢': 'ne1', '㗎': 'gaa3', '架': 'gaa3',
    
    # 常用短语
    '再见': 'zoi3 gin3', '见': 'gin3', '再': 'zoi3',
    '拜拜': 'baai1 baai3',
    '系咪': 'hai6 mai6', '咪': 'mai6',
    
    # 其他常用
    '人': 'jan4', '事': 'si6', '物': 'mat6', '地': 'dei6',
    '方': 'fong1', '个': 'go3', '只': 'zek3', '条': 'tiu4',
    '件': 'gin2', '本': 'bun2', '张': 'zoeng1',
    '钱': 'cin2', '嘢': 'je5', '工': 'gung1', '作': 'zok3',
}

def get_jyutping(text):
    """将中文转换为粤拼"""
    result = []
    i = 0
    while i < len(text):
        # 尝试匹配2字词
        if i + 1 < len(text):
            two_char = text[i:i+2]
            if two_char in JYUTPING_DICT:
                result.append(JYUTPING_DICT[two_char])
                i += 2
                continue
        
        # 匹配单字
        char = text[i]
        if char in JYUTPING_DICT:
            result.append(JYUTPING_DICT[char])
        elif char.strip():  # 非空白字符
            result.append(f'[{char}]')  # 未收录的字标记
        i += 1
    
    return ' '.join(result)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/lookup', methods=['POST'])
def lookup():
    data = request.get_json()
    text = data.get('text', '')
    if not text:
        return jsonify({'error': '请输入中文'}), 400
    
    jyutping = get_jyutping(text)
    return jsonify({
        'text': text,
        'jyutping': jyutping
    })

if __name__ == '__main__':
    print("=" * 40)
    print("🗣  粤拼查询工具已启动！")
    print("📍 打开浏览器访问: http://127.0.0.1:5000")
    print("⏹  按 Ctrl+C 停止服务")
    print("=" * 40)
    app.run(debug=True, port=5000)
