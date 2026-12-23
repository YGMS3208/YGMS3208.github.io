---
title: "チップシニングとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/chip-thinning/
description: "横方向の切込みが浅いと、1刃あたりの送りより切りくずが薄くなる現象。径方向の切込み ae が工具径の半分より小さいと、実際の切りくず厚さは1刃送りより薄くなる。薄すぎると刃がこすって摩耗が進むため、送りを上げて補う。補正の倍率は 1÷√…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
切削加工と工具

# チップシニングとは

ちっぷしにんぐChip thinning

横方向の切込みが浅いと、1刃あたりの送りより切りくずが薄くなる現象。

## チップシニングの仕組みと実務のポイント

径方向の切込み ae が工具径の半分より小さいと、実際の切りくず厚さは1刃送りより薄くなる。

（図：チップシニングは、横方向の切込み ae が工具径 D の半分より小さいと、切りくずが1刃あたりの送り fz より薄くなる現象。薄すぎると刃先がこすれて摩耗が早くなるので、送りを上げて、狙いの厚さに戻す（hex ＝ fz × 2√(ae/D − (ae/D)²)）。）

薄すぎると刃がこすって摩耗が進むため、送りを上げて補う。補正の倍率は 1÷√(1−(1−2ae/D)²) で、ae が直径の5%なら約2.3倍。

[チップシニングをもっと詳しく（図解のページへ）](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)

## 関連する用語

- [**エンドミル**側面と先端に刃のある、回して削る棒状の工具。マシニングセンタの基本工具。](https://ygms3208.github.io/machine-tools/glossary/end-mill/)
- [**ダウンカット**エンドミルの刃が、厚い所から食い付いて薄く抜ける向きで削る方法。](https://ygms3208.github.io/machine-tools/glossary/down-cut/)
- [**送り**工具を材料に対して進める速さ。旋削では1回転あたり、ミーリングでは1刃あたりの量で考える。](https://ygms3208.github.io/machine-tools/glossary/feed/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-chip-thinning)

---
出典：製造工程図鑑「チップシニングとは」https://ygms3208.github.io/machine-tools/glossary/chip-thinning/（更新 None、CC BY-NC 4.0）
