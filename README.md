# travel-destination

公开目的地数据集，供旅行目的地地图小程序读取。

## 数据文件

- `destinations.json`：`{ "count": N, "verified": N, "items": [...] }`
- Raw：https://raw.githubusercontent.com/kw17th/travel-destination/main/destinations.json

## 字段

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `name` | string | 条目名称 |
| `lat` | number | 纬度，5 位小数 |
| `lng` | number | 经度，5 位小数 |
| `city` | string | 城市 |
| `province` | string | 省份 / 州；海外条目可能为空 |
| `category` | string | 类目：旅游 / 餐厅 / 咖啡店 / 酒店 / 甜品店 / 面包烘焙 / 徒步线路 / 温泉 / 古镇 等 |
| `verified` | boolean | 已验证标记 |

## 收录口径

- 只收录目的地条目页；清单、盘点、合集类页面不收录。
- 不含联系方式、内部链接、备注与坐标来源。
- 坐标为登记口径，城市 / 镇级条目不是门牌级坐标。

## 重建

从条目笔记重建 `destinations.json`，并报告新增 / 移除 / 变更；公开仓库只跟踪 `destinations.json`，重建脚本与本地工具不发布到本仓库。
