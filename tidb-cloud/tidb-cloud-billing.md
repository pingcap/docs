---
title: TiDB Cloud Billing
summary: TiDB Cloudの課金体系について学びましょう。
---

# TiDB Cloud課金 {#tidb-cloud-billing} <!--Corresponding EN commit: 61ce6baf3a39e5044250751f06cd85167d098bd8-->

TiDB Cloudは、お客様が使用したリソースに応じて課金されます。

## 価格設定 {#pricing}

### TiDB Cloud Dedicatedの料金プラン {#pricing-for-tidb-cloud-dedicated}

<CustomContent language="en,zh">

[TiDB Cloud Dedicatedの料金詳細](https://www.pingcap.com/tidb-dedicated-pricing-details/)を参照してください。

</CustomContent>

<CustomContent language="ja">

[TiDB Cloud Dedicatedの料金詳細](https://pingcap.co.jp/tidb-dedicated-pricing-details/)を参照してください。

</CustomContent>

### {{{ .starter }}}の料金プラン {#pricing-for-starter}

<CustomContent language="en,zh">

[{{{ .starter }}}の料金詳細](https://www.pingcap.com/tidb-cloud-starter-pricing-details/)を参照してください。

</CustomContent>

<CustomContent language="ja">

[{{{ .starter }}}の料金詳細](https://pingcap.co.jp/tidb-cloud-starter-pricing-details/)を参照してください。

</CustomContent>

### {{{ .essential }}}の価格設定 {#pricing-for-essential}

{{{ .essential }}}では、アプリケーションの実際の使用量で**はなく**、プロビジョニングされたリクエストキャパシティユニット (RCU) の数に基づいて課金されます。<CustomContent language="en,zh">[{{{ .essential }}} の価格詳細](https://www.pingcap.com/tidb-cloud-essential-pricing-details/)をご覧ください。</CustomContent><CustomContent language="ja">[{{{ .essential }}} の価格詳細](https://pingcap.co.jp/tidb-cloud-essential-pricing-details/)をご覧ください。</CustomContent>

### {{{ .premium }}} の価格設定 {#pricing-for-premium}

{{{ .premium }}} の場合、基礎となるバックエンドノードやプロビジョニングされたディスクサイズではなく、実際の[リクエストキャパシティユニット（RCU）](/tidb-cloud/tidb-cloud-glossary.md#request-capacity-unit-rcu)の消費量と実際に使用するストレージに基づいて請求されます。<CustomContent language="en,zh">[{{{ .premium }}}の料金詳細](https://www.pingcap.com/tidb-cloud-premium-pricing-details/)をご覧ください。</CustomContent><CustomContent language="ja">[{{{ .premium }}}の料金詳細](https://pingcap.co.jp/tidb-cloud-premium-pricing-details/)をご覧ください。</CustomContent>

### {{{ .byoc }}} の料金 {#pricing-for-byoc}

{{{ .byoc}}} の費用には、クラウドプロバイダーに直接支払うインフラ料金、プロビジョニングされた vCPU キャパシティに基づく PingCAP BYOC サービス料金、および別途のサポート料金が含まれます。BYOC を利用するには、[Enterprise サポートプラン以上](/tidb-cloud/connected-care-overview.md#connected-care) が必要です。

{{{ .byoc }}} の料金情報については、<CustomContent language="en,zh">[営業担当にお問い合わせください](https://www.pingcap.com/contact-us/)。</CustomContent><CustomContent language="ja">[営業担当にお問い合わせください](https://pingcap.co.jp/contact-us/)。</CustomContent>

### {{{ .lake }}} の料金 {#pricing-for-lake}

TiDB Cloud Lake の料金は、warehouse、ストレージ、クラウドサービスの各料金で構成されます。<CustomContent language="en,zh">詳細については、[TiDB Cloud Lake Pricing & Billing](https://docs.pingcap.com/tidbcloudlake/pricing-billing/) を参照してください。</CustomContent><CustomContent language="ja">詳細については、[TiDB Cloud Lake Pricing & Billing](https://docs.pingcap.com/ja/tidbcloudlake/pricing-billing/) を参照してください。</CustomContent>

### TiDB Cloud Filesystem の料金 {#pricing-for-tidb-cloud-filesystem}

TiDB Cloud Filesystem では、読み取り、書き込み、ストレージ、およびインターネットエグレスに対して従量課金制を採用しており、組織のファイルシステムとリージョン全体で共有される月次の無料利用枠が提供されます。詳細については、[TiDB Cloud Filesystem Pricing Details](https://www.pingcap.com/tidb-cloud-filesystem-pricing-details/) を参照してください。

## 請求書 {#invoices}

組織内で`Organization Owner`または`Organization Billing Manager`の役割を担っている場合は、 TiDB Cloudの請求書情報を管理できます。それ以外の場合は、このセクションをスキップしてください。

支払い方法を設定した後、コストが割り当て (デフォルトでは 500 ドル) に達すると、 TiDB Cloud は請求書を生成します。割り当てを引き上げたい場合、または月に 1回の請求書を受け取りたい場合は、<CustomContent language="en,zh">[営業担当者にお問い合わせください](https://www.pingcap.com/contact-us/)。</CustomContent><CustomContent language="ja">[営業担当者にお問い合わせください](https://pingcap.co.jp/contact-us/)。</CustomContent>

<CustomContent language="en,zh">

> **Note:**
>
> [AWS Marketplace](https://aws.amazon.com/marketplace) 、 [Azure Marketplace](https://azuremarketplace.microsoft.com/) 、 [Google Cloud Marketplace](https://console.cloud.google.com/marketplace) 、または[アリババクラウドマーケットプレイス](https://marketplace.alibabacloud.com/)Cloud Marketplace を通じてTiDB Cloudにサインアップした場合、AWS アカウント、Azure アカウント、Google Cloud アカウント、または Alibaba Cloud アカウントを通じて直接支払うことはできますが、 TiDB Cloudコンソールで支払い方法を追加したり、請求書をダウンロードしたりできません。

</CustomContent>

<CustomContent language="ja">

> **Note:**
>
> [AWS Marketplace](https://aws.amazon.com/marketplace) 、 [Azure Marketplace](https://azuremarketplace.microsoft.com/) 、または[Google Cloud Marketplace](https://console.cloud.google.com/marketplace)経由でTiDB Cloudにサインアップした場合、AWSアカウント、Azureアカウント、またはGoogle Cloudアカウントを通じて直接支払いを行えますが、 TiDB Cloudコンソールで支払い方法を追加したり、請求書をダウンロードしたりできません。

</CustomContent>

お客様が弊社の営業担当に連絡して月次請求書の発行を依頼すると、 TiDB Cloudは毎月初めに前月分の請求書を自動的に作成します。

請求金額には、TiDBリソースの使用消費量、割引、バックアップストレージ費用、サポートサービス費用、クレジット消費量、および組織内のデータ送信費用が含まれます。

毎月の請求書ごとに：

- TiDB Cloudは毎月9日に請求書をお送りします。1日から9日までは前月の料金明細は表示できませんが、請求コンソールから当月のリソース使用状況を確認できます。
- 請求書の支払い方法は、原則としてクレジットカードによる引き落としとなります。他の支払い方法をご希望の場合は、チケットリクエストを送信してお知らせください。
- 今月と前月の料金の概要と詳細をご覧いただけます。

> **Note:**
>
> 請求金額の引き落としはすべて、第三者プラットフォームであるStripeを通じて行われます。

請求書の一覧を表示するには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。

2. 左側のナビゲーションペインで、 **Billing**をクリックします。

3. **Billing**ページで、**Invoices**タブをクリックします。

## 請求明細 {#billing-details}

組織内で`Organization Owner`または`Organization Billing Manager`の役割を担っている場合は、 TiDB Cloudの請求詳細を表示およびエクスポートできます。それ以外の場合は、このセクションをスキップしてください。

支払い方法を設定すると、 TiDB Cloudは過去の月の請求書と請求明細を生成し、毎月初めに当月の請求明細を生成します。請求明細には、組織のTiDBリソース使用量、割引、バックアップストレージ費用、データ転送費用、サポートサービス費用、クレジット消費量、プロジェクト分割情報などが含まれます。

> **Note:**
>
> 遅延その他の理由により、当月の請求明細は参考情報であり、正確性を保証するものではありません。TiDB Cloudは過去の請求書の正確性を保証するため、原価計算やその他のニーズに対応できます。

請求明細を確認するには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。

2. 左側のナビゲーションペインで、 **Billing**をクリックします。

**Billing**ページでは、デフォルトで**Bills**タブが表示されます。

**Bills**タブには、プロジェクト別およびインスタンス別の請求概要と、サービス別の請求概要が表示されます。また、使用状況の詳細を確認したり、データをCSV形式でダウンロードしたりすることもできます。

> **Note:**
>
> - **Bills** データと **Cost Explorer** または **Usage Details** の CSV ダウンロード内のデータは、異なる粒度レベルで処理および表示されます。**Bills** データは月次精算用に計算される一方、**Cost Explorer** と **Usage Details** の CSV ダウンロードでは、日、サービス、プロジェクト、クラスター、またはリソースごとのような、より細かい内訳が提供されます。その結果、異なる集計レベルでの丸めにより、合計値がわずかに異なる場合があります。
> - **Cost Explorer** と **Usage Details** の CSV ダウンロードは、使用量とコストの分析を目的としています。これらのデータソースに差異がある場合、請求書に表示される金額が最終的に支払うべき金額です。

ストレージに関連する請求の説明は次のとおりです。

- **Row-based storage**: TiDB テーブルはデフォルトで行ベースのストレージを使用し、データは **TiKV** に保存されます。 <!--**Use case:** Core online transactional processing (OLTP) workloads that require low-latency reads and writes.-->

- **Columnar storage**: 列指向ストレージは **TiFlash** エンジンによって提供されます。 <!--**Use case:** Online analytical processing (OLAP) workloads that benefit from real-time columnar acceleration without requiring additional ETL.-->

- **Dual-layer encryption**: 行ベースのストレージと列指向ストレージはどちらも二重層暗号化をサポートしています。このメカニズムは、2つの独立した暗号化レイヤーでデータを保護し、1つのレイヤーが侵害された場合でもデータが保護された状態を維持できるようにします。

    - Storage-layer encryption: 基盤となるクラウドプロバイダーは、ネイティブのストレージ暗号化メカニズムを使用して、保存中のすべてのデータを暗号化します。
    - Database-layer encryption: クラウドプロバイダーの暗号化に加えて、TiDB Cloud は顧客管理暗号化キー (CMEK) またはエスクロー鍵のいずれかを使用して、自動的に第 2 の暗号化レイヤーを適用します。

<!--**Use case:** Workloads with strict security and compliance requirements, such as those in the financial services, government, and healthcare industries.-->

## コストエクスプローラー {#cost-explorer}

組織内で`Organization Owner`または`Organization Billing Manager`の役割を担っている場合は、 TiDB Cloudの使用コストを表示および分析できます。それ以外の場合は、このセクションをスキップしてください。

組織のコストレポートを分析およびカスタマイズするには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。
2. 左側のナビゲーションペインで、 **Billing**をクリックします。
3. **Billing**ページで、 **Cost Explorer**タブをクリックします。
4. **Cost Explorer**タブで、右上隅の**Filter**セクションを展開してレポートをカスタマイズします。期間を設定したり、グループ化オプション（サービス、プロジェクト、クラスター、リージョン、製品タイプ、料金タイプなど）を選択したり、特定のサービス、プロジェクト、クラスター、またはリージョンを選択してフィルターを適用したりできます。コストエクスプローラーには、次の情報が表示されます。

    - **Cost Graph**：選択した期間におけるコストの推移を視覚化します。**Monthly**、**Daily**、**Total**の各表示を切り替えることができます。
    - **Cost Breakdown**：選択したグループ分けオプションに基づいて、コストの詳細な内訳を表示します。さらに分析したい場合は、データをCSV形式でダウンロードできます。

## 請求プロファイル {#billing-profile}

有料で利用している組織は請求プロファイルを作成できます。このプロファイルの情報は、税金の計算に使用されます。

組織の請求プロファイルを表示または更新するには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。
2. 左側のナビゲーションペインで、 **Billing**をクリックします。
3. **Billing**ページで、 **Billing Profile**タブをクリックします。

請求プロファイルには4つの項目があります。

### 会社名（任意） {#company-name-optional}

この項目を指定すると、請求書には組織名の代わりにこの名前が表示されます。

### 請求用メールアドレス（任意） {#billing-email-optional}

この項目を指定すると、請求書やその他の請求関連の通知がこのメールアドレスに送信されます。

### 主要事業所住所 {#primary-business-address}

これは、 TiDB Cloudサービスを購入する企業の住所です。適用される税金の計算に使用されます。

### 事業税番号（任意） {#business-tax-id-optional}

貴社がVAT/GSTに登録されている場合は、有効なVAT/GST IDを入力してください。この情報をご提供いただくことで、該当する場合、VAT/GSTの課税が免除されます。これは、VAT/GST登録により特定の税金免除または還付が認められる地域で事業を営む企業にとって重要です。

## クレジット {#credits}

TiDB Cloudは、概念実証（PoC）ユーザー向けに一定数のクレジットを提供しています。1クレジットは1米ドルに相当します。クレジットは有効期限が切れる前に、TiDBの利用料金の支払いに使用できます。

> **Tip:**
>
> PoC を申請するには、 [TiDB Cloudを使用して概念実証（PoC）を実施する](/tidb-cloud/tidb-cloud-poc.md)を参照してください。

クレジットに関する詳細情報は、**Credits**タブで確認できます。そこには、合計クレジット数、利用可能なクレジット数、現在の使用状況、およびステータスが含まれます。

クレジット情報を確認するには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。
2. 左側のナビゲーションペインで、 **Billing**をクリックします。
3. **Billing**ページで、 **Credits**タブをクリックします。

> **Note:**
>
> - お支払い方法を設定すると、リソース使用料はまず未使用のクレジットから差し引かれ、次に設定したお支払い方法から差し引かれます。
> - クレジットはサポートプランの料金の支払いには使用できません。

> **Warning:**
>
> PoCプロセス中：
>
> - お支払い方法を追加する前にすべてのクレジットが期限切れになった場合、新しいTiDB Cloud Dedicatedクラスターを作成できません。3日後には、既存のすべてのTiDB Cloud Dedicatedクラスターがリサイクルされます。7日後には、すべてのバックアップがリサイクルされます。処理を再開するには、お支払い方法を追加してください。
> - 支払い方法を追加した後にすべてのクレジットが期限切れになった場合でも、PoCプロセスは続行され、手数料は支払い方法から差し引かれます。

## 割引 {#discounts}

組織内で`Organization Owner`または`Organization Billing Manager`の役割を担っている場合は、 **Discounts**タブでTiDB Cloudの割引情報を確認できます。それ以外の場合は、このセクションをスキップしてください。

割引情報には、お客様が受けたすべての割引、そのステータス、割引率、割引の開始日と終了日が含まれます。

割引情報を確認するには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。
2. 左側のナビゲーションペインで、 **Billing**をクリックします。
3. **Billing**ページで、 **Discounts**タブをクリックします。

## 支払方法 {#payment-method}

> **Note:**
>
> 新しい TiDB Cloud アカウントにはそれぞれ無料トライアルが付属しています。これを利用するために、AWS Marketplace の無料トライアルにサブスクライブしたり、AWS の請求アカウントをリンクしたりする必要はありません。

組織内で`Organization Owner`または`Organization Billing Manager`の役割を担っている場合は、 TiDB Cloudの支払い情報を管理できます。それ以外の場合は、このセクションをスキップしてください。

<CustomContent language="en,zh">

> **Note:**
>
> [AWS Marketplace](https://aws.amazon.com/marketplace) 、 [Azure Marketplace](https://azuremarketplace.microsoft.com/) 、 [Google Cloud Marketplace](https://console.cloud.google.com/marketplace) 、または[アリババクラウドマーケットプレイス](https://marketplace.alibabacloud.com/)Cloud Marketplace を通じてTiDB Cloudにサインアップした場合、AWS アカウント、Azure アカウント、Google Cloud アカウント、または Alibaba Cloud アカウントを通じて直接支払うことはできますが、 TiDB Cloudコンソールで支払い方法を追加したり、請求書をダウンロードしたりできません。

</CustomContent>

<CustomContent language="ja">

> **Note:**
>
> [AWS Marketplace](https://aws.amazon.com/marketplace) 、 [Azure Marketplace](https://azuremarketplace.microsoft.com/) 、または[Google Cloud Marketplace](https://console.cloud.google.com/marketplace)経由でTiDB Cloudにサインアップした場合、AWSアカウント、Azureアカウント、またはGoogle Cloudアカウントを通じて直接支払いを行えますが、 TiDB Cloudコンソールで支払い方法を追加したり、請求書をダウンロードしたりできません。

</CustomContent>

料金は、ご利用のリソースに応じて、登録済みのクレジットカードから引き落とされます。有効なクレジットカードを追加するには、以下のいずれかの方法をご利用ください。

- TiDB Cloud Dedicatedクラスターを作成する場合：

    1. **Create Resource**ページで、 **Add Credit Card**をクリックします。
    2. **Add a Card**ダイアログで、カード情報と請求先住所を入力してください。
    3. **Save Card**をクリックしてください。

- 請求コンソールではいつでも：

    1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。
    2. 左側のナビゲーションペインで、 **Billing**をクリックします。
    3. **Billing**ページで、 **Payment Method**タブをクリックし、 **Add a New Card**をクリックします。
    4. クレジットカード情報とクレジットカードの住所を入力し、 **Save Card**をクリックしてください。

        [**Billing profile**](#billing-profile)で主要事業所住所を指定しない場合、税金計算には、クレジットカードの住所が主要事業所住所として使用されます。主要事業所住所は**Billing profile**でいつでも更新できます。

> **Note:**
>
> クレジットカードの機密データのセキュリティを確保するため、 TiDB Cloudは顧客のクレジットカード情報を一切保存せず、サードパーティの決済プラットフォームであるStripeに保存します。すべての請求処理はStripeを通じて行われます。

複数のクレジットカードを登録し、請求コンソールの支払い方法でそのうちの1枚をデフォルトのクレジットカードとして設定できます。設定後、以降の請求は自動的にデフォルトのクレジットカードから引き落とされます。

デフォルトのクレジットカードを設定するには、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。
2. 左側のナビゲーションペインで、 **Billing**をクリックします。
3. **Billing**ページで、 **Payment Method**タブをクリックします。
4. クレジットカード一覧からクレジットカードを選択し、デフォルトのクレジットカードとして設定するかどうかを尋ねられたら**Yes**をクリックしてください。

## 契約 {#contract}

組織内で`Organization Owner`または`Organization Billing Manager`の役割を担っている場合は、 TiDB CloudコンソールでカスタマイズされたTiDB Cloudサブスクリプションを管理して、コンプライアンス要件を満たせます。それ以外の場合は、このセクションをスキップしてください。

弊社営業担当者と契約内容について合意し、オンラインで契約内容を確認して承認するためのメールを受け取った場合は、以下の手順を実行してください。

1. [TiDB Cloudコンソール](https://tidbcloud.com)では、左上隅のコンボボックスを使用して、対象の組織に切り替えてください。
2. 左側のナビゲーションペインで、 **Billing**をクリックします。
3. **Billing**ページで、 **Contract**タブをクリックします。
4. **Contract**タブで、確認したい契約を見つけ、その契約の行にある**...**をクリックします。

<CustomContent language="en,zh">

契約について詳しく知りたい場合は、[営業担当者にお問い合わせください](https://www.pingcap.com/contact-us/)。

</CustomContent>

<CustomContent language="ja">

契約について詳しく知りたい場合は、[営業担当者にお問い合わせください](https://pingcap.co.jp/contact-us/)。

</CustomContent>

## クラウドプロバイダーマーケットプレイスからの請求 {#billing-from-cloud-provider-marketplace}

<CustomContent language="en,zh">

組織内で`Organization Owner`または`Organization Billing Manager`の役割を担っている場合は、 TiDB Cloudアカウントをクラウドプロバイダー (AWS、Azure、Google Cloud、または Alibaba Cloud) の請求アカウントにリンクできます。それ以外の場合は、このセクションをスキップしてください。

</CustomContent>

<CustomContent language="ja">

組織内で`Organization Owner`または`Organization Billing Manager`の役割を担っている場合は、 TiDB Cloudアカウントをクラウドプロバイダー (AWS、Azure、または Google Cloud) の請求アカウントにリンクできます。それ以外の場合は、このセクションをスキップしてください。

</CustomContent>

TiDB Cloudを初めてご利用になる方で、 TiDB Cloudアカウントをお持ちでない場合は、ご利用のクラウドプロバイダーのマーケットプレイスからTiDB Cloudアカウントに登録し、クラウドプロバイダーの請求アカウントを通じて利用料金をお支払いいただけます。

<CustomContent language="en,zh">

- [AWS Marketplace](https://aws.amazon.com/marketplace)からサインアップするには、 [AWS Marketplace](https://aws.amazon.com/marketplace)で`TiDB Cloud`を検索し、 TiDB Cloudを購読してから、画面の指示に従ってTiDB Cloudアカウントを設定してください。
- [Azure Marketplace](https://azuremarketplace.microsoft.com)からサインアップするには、 [Azure Marketplace](https://azuremarketplace.microsoft.com)で`TiDB Cloud`を検索し、 TiDB Cloudを購読してから、画面の指示に従ってTiDB Cloudアカウントを設定してください。
- [Google Cloud Marketplace](https://console.cloud.google.com/marketplace)からサインアップするには、 [Google Cloud Marketplace](https://console.cloud.google.com/marketplace)で`TiDB Cloud`を検索し、 TiDB Cloudを購読してから、画面の指示に従ってTiDB Cloudアカウントを設定してください。
- [Alibaba Cloud Marketplace](https://marketplace.alibabacloud.com/)からサインアップするには、[Alibaba Cloud Marketplace](https://marketplace.alibabacloud.com/)で`TiDB Cloud`を検索し、 TiDB Cloudにサブスクライブし、画面上の指示に従ってTiDB Cloudアカウントを設定します。

既にTiDB Cloudアカウントをお持ちで、AWS、Azure、Google Cloud、またはAlibaba Cloudの請求アカウントを通じて利用料金を支払いたい場合は、 TiDB CloudアカウントをAWS、Azure、Google Cloud、またはAlibaba Cloudの請求アカウントにリンクできます。

</CustomContent>

<CustomContent language="ja">

- [AWS Marketplace](https://aws.amazon.com/marketplace)からサインアップするには、 [AWS Marketplace](https://aws.amazon.com/marketplace)で`TiDB Cloud`を検索し、 TiDB Cloudを購読してから、画面の指示に従ってTiDB Cloudアカウントを設定してください。
- [Azure Marketplace](https://azuremarketplace.microsoft.com)からサインアップするには、 [Azure Marketplace](https://azuremarketplace.microsoft.com)で`TiDB Cloud`を検索し、 TiDB Cloudを購読してから、画面の指示に従ってTiDB Cloudアカウントを設定してください。
- [Google Cloud Marketplace](https://console.cloud.google.com/marketplace)からサインアップするには、 [Google Cloud Marketplace](https://console.cloud.google.com/marketplace)で`TiDB Cloud`を検索し、 TiDB Cloudを購読してから、画面の指示に従ってTiDB Cloudアカウントを設定してください。

既にTiDB Cloudアカウントをお持ちで、AWS、Azure、またはGoogle Cloudの請求アカウントを通じて利用料金を支払いたい場合は、 TiDB CloudアカウントをAWS、Azure、またはGoogle Cloudの請求アカウントにリンクできます。

</CustomContent>

<SimpleTab>
<div label="AWS Marketplace">

> **Note:**
>
> AWS Marketplace 経由で無料トライアルにサブスクライブするには、新しい TiDB Cloud アカウントを作成する必要があります。このトライアルサブスクリプションは既存のアカウントにリンクできません。すでに TiDB Cloud アカウントをお持ちで AWS 経由で支払いたい場合は、以下の請求アカウントのリンク手順に従ってください。

TiDB CloudアカウントをAWSの請求アカウントにリンクするには、以下の手順に従ってください。

1. [AWS Marketplaceページ](https://aws.amazon.com/marketplace)を開き、 `TiDB Cloud`を検索して、検索結果から**TiDB Cloud**を選択します。TiDB Cloud の製品ページが表示されます。

2. TiDB Cloud製品ページで、 **Continue to Subscribe**をクリックします。注文ページが表示されます。

3. 注文ページで**Subscribe**をクリックし、次に**Set Up your Account**をクリックしてください。TiDB Cloudのサインアップページに移動します。

4. サインアップページの上部にある通知を確認し、 **Sign in**をクリックしてください。

5. TiDB Cloudアカウントでサインインしてください。**Link to Your AWS Billing Account**ページが表示されます。

6. **Link to Your AWS Billing Account**ページで、対象の組織を選択し、 **Link**をクリックしてAWS請求アカウントにリンクします。

    > **Note:**
    >
    > 組織が既にTiDB Cloudで支払い方法を登録している場合、その組織の既存の支払い方法は、新たに追加されたAWS請求アカウントに置き換えられます。

</div>

<div label="Azure Marketplace">

TiDB CloudアカウントをAzureの請求アカウントにリンクするには、以下の手順に従ってください。

1. [Azure Marketplace ページ](https://azuremarketplace.microsoft.com)を開き、 `TiDB Cloud`を検索して、検索結果から**TiDB Cloud on Azure (PREVIEW)**を選択します。TiDB Cloud の製品ページが表示されます。

2. TiDB Cloud製品ページで、 **Get It Now**をクリックし、利用規約に同意してから、 **Continue**をクリックして注文ページに進んでください。

    > **Note:**
    >
    > Microsoft アカウントに国と地域の情報を追加していない場合は、 **Continue**をクリックする前にその情報を入力する必要があります。

3. 注文ページで**Subscribe**をクリックし、 **Basics**タブで必要な情報を入力してから、 **Review + subscribe**をクリックします。内容に問題がなければ**Subscribe**をクリックし、購読が完了するまで数秒お待ちください。

4. 購読手続きが完了したら、 **Configure account now**をクリックしてください。TiDB Cloudのサインアップページに移動します。

5. サインアップページの上部にある通知を確認し、 **Sign in**をクリックしてください。

6. TiDB Cloudアカウントでサインインしてください。**Link to Your Azure Billing Account**ページが表示されます。

7. **Link to Your Azure Billing Account**ページで、対象の組織を選択し、 **Link**をクリックして AWS 請求アカウントにリンクします。

    > **Note:**
    >
    > 組織が既にTiDB Cloudで支払い方法を登録している場合、その組織の既存の支払い方法は、新たに追加されたAzure請求アカウントに置き換えられます。

</div>

<div label="Google Cloud Marketplace">

TiDB CloudアカウントをGoogle Cloudの請求アカウントにリンクするには、以下の手順に従ってください。

1. [Google Cloud Marketplace のページ](https://console.cloud.google.com/marketplace)を開き、 `TiDB Cloud`を検索し、検索結果から**TiDB Cloud**を選択します。TiDB Cloudの製品ページが表示されます。

2. TiDB Cloud製品ページで、 **SUBSCRIBE**をクリックします。購読ページが表示されます。

3. 購読ページで**Subscribe**をクリックし、次に**Go to product page**をクリックします。TiDB Cloudのサインアップページに移動します。

4. サインアップページの上部にある通知を確認し、 **Sign in**をクリックしてください。

5. TiDB Cloudアカウントでサインインしてください。Google Cloudの請求アカウントにリンクするためのページが表示されます。

6. ページ上で対象の組織を選択し、 **Link**をクリックしてGoogle Cloudの請求アカウントにリンクします。

    > **Note:**
    >
    > 組織が既にTiDB Cloudで支払い方法を登録している場合、その組織の既存の支払い方法は、新たに追加されたGoogle Cloudの請求アカウントに置き換えられます。

</div>

<CustomContent language="en,zh">

<div label="Alibaba Cloud Marketplace">

TiDB CloudアカウントをAlibaba Cloudの請求アカウントにリンクするには、以下の手順に従ってください。

1. [アリババクラウドマーケットプレイスページ](https://marketplace.alibabacloud.com/)ページを開き、 `TiDB Cloud`を検索し、検索結果から**TiDB Cloud**を選択します。 TiDB Cloudの製品ページが表示されます。

2. TiDB Cloud製品ページで**Activate Now**をクリックし、画面の指示に従って従量課金モードを確認し、有効化アプリケーションを表示します。

3. 購読ページで、 TiDB Cloudの購読情報を探し、 **Auto Login**をクリックしてください。TiDB Cloudのサインアップページに移動します。

4. サインアップページの上部にある通知を確認し、 **Sign in**をクリックしてください。

5. TiDB Cloudアカウントでサインインしてください。Alibaba Cloudの請求アカウントにリンクするためのページが表示されます。

6. ページ上で対象の組織を選択し、 **Link**をクリックしてAlibaba Cloudの請求アカウントにリンクしてください。

    > **Note:**
    >
    > 組織が既にTiDB Cloudで支払い方法を登録している場合、その組織の既存の支払い方法は、新たに追加されたAlibaba Cloudの請求アカウントに置き換えられます。

</div>
</CustomContent>
</SimpleTab>
