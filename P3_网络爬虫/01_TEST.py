import requests
from lxml import html

target_url = "https://www.tiobe.com/tiobe-index/"
response = requests.get(target_url)
# print(response.text)
doc = html.fromstring(response.text)
tiobe_head_list = doc.xpath("//table[@id='top20']/thead/tr/th/text()")
print(tiobe_head_list)
tiobe_tr_list = doc.xpath("//table[@id='top20']/tbody/tr")
tiobe_data_list = []
for tr in tiobe_tr_list:
    td_list = tr.xpath("./td/text()")
    print(td_list)
    tiobe_data_list.append(td_list)
print(tiobe_data_list)

"""
Xpath 语法

/ 从根节点的直接子元素
// 从任意位置选择节点
. 当前节点下查找
[n] 选择第n个元素
[last()] 选择最后一个元素
[@attr] 选择有该属性的元素
[@attr='value'] 选择该属性为指定值的元素
* 匹配任何元素节点
@* 匹配元素的任何属性
text() 获取文本内容
"""
