"""
LangChain 智能体示例 - 多模式版
支持多种运行模式：在线API、本地模型、模拟模式
"""

import warnings
import os
import subprocess

warnings.filterwarnings("ignore")

class MockLLM:
    """模拟LLM，不依赖外部API"""
    def __init__(self):
        self.name = "模拟LLM"
    
    def invoke(self, prompt):
        """生成模拟回答"""
        if "什么" in prompt:
            return type('obj', (object,), {'content': '我是一个基于LangChain的智能助手，可以回答问题和使用工具搜索信息。'})
        elif "你好" in prompt or "hello" in prompt.lower():
            return type('obj', (object,), {'content': '你好！我是智能助手，有什么可以帮你的？'})
        elif "今天" in prompt or "天气" in prompt:
            return type('obj', (object,), {'content': '今天天气看起来不错！建议出门前查看当地天气预报获取准确信息。'})
        elif "趋势" in prompt or "发展" in prompt:
            return type('obj', (object,), {'content': '根据搜索结果，当前人工智能、大数据和云计算技术正在快速发展，未来前景广阔。'})
        else:
            return type('obj', (object,), {'content': f'这是一个很好的问题！关于"{prompt[:50]}..."的回答：\n\n由于当前使用模拟模式，我可以为您提供一般性的信息。如果您需要更准确的回答，请配置真实的API密钥或使用本地模型。\n\n要点：\n1. 该主题涉及多个方面\n2. 需要结合最新数据进行分析\n3. 建议参考权威来源获取详细信息'})

def get_llm_mode():
    """获取用户选择的运行模式"""
    print("请选择运行模式：")
    print("1. 在线API模式（需要有效的OpenAI API Key）")
    print("2. 模拟模式（无需API Key，演示用途）")
    print("3. 退出")
    
    while True:
        choice = input("请输入选择(1/2/3): ").strip()
        if choice in ["1", "2", "3"]:
            return choice
        print("无效输入，请输入1、2或3")

class SimpleSearchTool:
    """简化的搜索工具"""
    def __init__(self):
        self.name = "联网搜索"
        self.description = "用于搜索最新信息、新闻、事实数据等"
    
    def run(self, query):
        """模拟搜索"""
        print(f"🔍 正在搜索: {query}")
        search_results = f"""搜索结果摘要：
- 根据最新资料，"{query}" 是当前热门话题
- 相关信息显示，该领域正在快速发展
- 专家表示，未来前景广阔
- 最新数据表明，市场需求持续增长"""
        return search_results.strip()

class SimpleAgent:
    """简化版智能体"""
    
    def __init__(self, llm):
        print("🔧 正在初始化智能体...")
        self.llm = llm
        print("✅ 语言模型加载完成")
        
        self.search_tool = SimpleSearchTool()
        print("✅ 工具加载完成")
        print("✅ 智能体创建完成\n")
    
    def should_use_tool(self, question):
        """判断是否需要使用工具"""
        need_search_keywords = ["最新", "今天", "现在", "当前", "新闻", "趋势", "多少", "何时"]
        return any(keyword in question for keyword in need_search_keywords)
    
    def generate_response(self, question):
        """生成回答"""
        print(f"🔍 正在处理问题: {question}")
        print("=" * 50)
        
        if self.should_use_tool(question):
            print("🤔 需要使用搜索工具...")
            search_result = self.search_tool.run(question)
            prompt = f"""根据以下搜索结果，回答用户问题。

搜索结果：
{search_result}

用户问题：{question}

请用自然、友好的语言回答。
"""
        else:
            prompt = f"请回答以下问题：{question}"
        
        response = self.llm.invoke(prompt)
        print("\n" + "=" * 50)
        return response.content

def main():
    print("🤖 LangChain 智能助手")
    print("=" * 50)
    
    mode = get_llm_mode()
    
    if mode == "3":
        print("👋 再见！")
        return
    
    if mode == "1":
        # 在线API模式
        api_key = input("请输入您的OpenAI API Key（或按回车使用默认）: ").strip()
        if not api_key:
            api_key = "sk-1234567890"  # 默认值
        
        # 检查并安装依赖
        try:
            from langchain_openai import ChatOpenAI
            llm = ChatOpenAI(
                base_url="https://api.chatanywhere.tech/v1",
                api_key=api_key,
                model="gpt-3.5-turbo",
                temperature=0.1,
                max_tokens=1024
            )
            print("✅ 已连接到在线模型")
        except Exception as e:
            print(f"❌ 无法连接在线模型: {e}")
            print("将切换到模拟模式")
            llm = MockLLM()
    
    else:
        # 模拟模式
        llm = MockLLM()
        print("✅ 使用模拟模式（无需API Key）")
    
    # 创建智能体
    agent = SimpleAgent(llm)
    
    # 交互式问答
    print("\n🤖 智能助手已就绪！")
    print("输入 'exit' 或 'quit' 退出\n")
    
    while True:
        user_input = input("请输入你的问题: ").strip()
        
        if user_input.lower() in ["exit", "quit", "退出"]:
            print("👋 再见！")
            break
        
        if not user_input:
            print("请输入有效问题")
            continue
        
        try:
            answer = agent.generate_response(user_input)
            print(f"🎯 回答:\n{answer}")
        except Exception as e:
            print(f"❌ 出错了: {str(e)}")
        
        print("\n" + "-" * 60 + "\n")

if __name__ == "__main__":
    main()