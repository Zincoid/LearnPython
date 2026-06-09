"""
TMDB TOP 300 电影数据分析
功能：读取电影数据，进行数据处理和可视化分析
"""
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.axes import Axes
from typing import Dict, Tuple


def setup_chinese_font() -> None:
    """配置中文字体显示"""
    plt.rcParams['font.sans-serif'] = ['Noto Sans CJK JP']
    plt.rcParams['axes.unicode_minus'] = False


def load_and_process_data(file_path: str) -> pd.DataFrame:
    """
    加载并处理电影数据
    
    Args:
        file_path: CSV文件路径
        
    Returns:
        处理后的DataFrame
    """
    # 读取数据，指定需要的列和数据类型
    df = pd.read_csv(
        file_path,
        usecols=['name', 'year', 'date', 'tags', 'length', 'score', 'language'],
        dtype={'year': 'Int64'}  # Int64支持空值
    )
    
    # 检查缺失值
    print("缺失值统计：")
    print(df.isnull().sum())
    print()
    
    # 用date字段的前4位填充year的空值
    df['year'] = df['year'].fillna(df['date'].str[:4])
    
    return df


def create_year_trend_chart(
    df: pd.DataFrame, 
    axes: Axes
) -> None:
    """
    创建电影数量年变化折线图
    
    Args:
        df: 电影数据DataFrame
        axes: matplotlib子图对象
    """
    # 按年份分组统计
    year_count_series = df.groupby('year')['year'].count()
    min_year = year_count_series.index.min()
    max_year = year_count_series.index.max()
    
    # 准备数据
    x = range(min_year, max_year + 1)
    y = [int(year_count_series.get(i, 0)) for i in x]
    
    # 绘制折线图
    axes.plot(x, y, 'g')
    axes.set_title('电影数量年变化折线图', fontsize=15)
    axes.set_xlabel('年份', fontsize=12)
    axes.set_ylabel('数量', fontsize=12)
    axes.set_xticks(x[::8])
    axes.set_yticks(range(0, max(y) + 1, 3))
    axes.grid(linestyle='--', alpha=0.5)


def create_language_distribution_chart(
    df: pd.DataFrame, 
    axes: Axes
) -> None:
    """
    创建电影语言分布柱状图
    
    Args:
        df: 电影数据DataFrame
        axes: matplotlib子图对象
    """
    # 按语言分组统计并排序
    language_count_series = (
        df.groupby('language')['language']
        .count()
        .sort_values(ascending=False)
    )
    
    # 绘制柱状图
    axes.bar(
        language_count_series.index, 
        language_count_series.values, 
        width=0.7, 
        color='r'
    )
    axes.set_title('电影语言分布柱状图', fontsize=15)
    axes.set_xlabel('语言', fontsize=12)
    axes.set_ylabel('数量', fontsize=12)
    axes.grid(linestyle='--', alpha=0.5)
    axes.tick_params(axis='x', rotation=90)
    axes.set_axisbelow(True)


def create_genre_distribution_chart(
    df: pd.DataFrame, 
    axes: Axes
) -> None:
    """
    创建电影类型分布柱状图
    
    Args:
        df: 电影数据DataFrame
        axes: matplotlib子图对象
    """
    # 统计每种类型的数量
    type_count: Dict[str, int] = {}
    for tags in df['tags'].str.split(','):
        for tag in tags:
            type_count[tag] = type_count.get(tag, 0) + 1
    
    # 绘制柱状图
    axes.bar(type_count.keys(), type_count.values(), width=0.7, color='b')
    axes.set_title('电影类型分布柱状图', fontsize=15)
    axes.set_xlabel('类型', fontsize=12)
    axes.set_ylabel('数量', fontsize=12)
    axes.grid(linestyle='--', alpha=0.5)
    axes.tick_params(axis='x', rotation=90)
    axes.set_axisbelow(True)


def create_score_distribution_chart(
    df: pd.DataFrame, 
    axes: Axes
) -> None:
    """
    创建电影评分分布饼状图
    
    Args:
        df: 电影数据DataFrame
        axes: matplotlib子图对象
    """
    # 按评分分组统计
    score_count_series = df.groupby('score')['score'].count()
    total = score_count_series.sum()
    
    # 筛选占比>=2%的评分
    large_count_series = score_count_series.loc[
        score_count_series.values / total >= 0.02
    ]
    small_count_series = score_count_series.loc[
        score_count_series.values / total < 0.02
    ]
    
    # 将小占比的合并为"其他"
    if small_count_series.size > 0:
        large_count_series['其他'] = small_count_series.sum()
    
    # 绘制饼图
    axes.pie(
        large_count_series.values, 
        labels=large_count_series.index, 
        autopct='%.2f%%', 
        startangle=0, 
        radius=1
    )
    axes.set_title('电影评分分布饼状图', fontsize=15)
    plt.legend(loc='lower center', ncol=4, bbox_to_anchor=(0.5, -0.15))


def create_analysis_visualization(
    df: pd.DataFrame, 
    output_path: str = 'data/top_300_movies_analysis.png'
) -> None:
    """
    创建完整的电影数据分析可视化图表
    
    Args:
        df: 电影数据DataFrame
        output_path: 图片保存路径
    """
    # 创建2x2的子图布局
    figure, axes = plt.subplots(2, 2, figsize=(20, 12), dpi=100)
    figure.suptitle('TMDB-TOP300-MOVIES 数据分析', x=0.5, y=0.95, fontsize=25)
    figure.subplots_adjust(wspace=0.15, hspace=0.4)
    
    # 获取四个子图对象
    axes_1: Axes = axes[0, 0]
    axes_2: Axes = axes[0, 1]
    axes_3: Axes = axes[1, 0]
    axes_4: Axes = axes[1, 1]
    
    # 创建四个图表
    create_year_trend_chart(df, axes_1)
    create_language_distribution_chart(df, axes_2)
    create_genre_distribution_chart(df, axes_3)
    create_score_distribution_chart(df, axes_4)
    
    # 保存图片
    plt.savefig(output_path, bbox_inches='tight')
    print(f"分析图表已保存至: {output_path}")
    
    # 显示图表（可选）
    plt.show()


def main():
    """主函数：执行完整的数据分析流程"""
    # 配置中文字体
    setup_chinese_font()
    
    # 加载和处理数据
    print("=" * 50)
    print("开始加载和处理数据...")
    print("=" * 50)
    df = load_and_process_data('data/top_300_movies.csv')
    print(f"数据加载完成，共 {len(df)} 条记录\n")
    
    # 创建可视化分析
    print("=" * 50)
    print("开始生成数据分析图表...")
    print("=" * 50)
    create_analysis_visualization(df)
    
    print("\n" + "=" * 50)
    print("数据分析完成！")
    print("=" * 50)


if __name__ == '__main__':
    main()
