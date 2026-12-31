---
title: TiDB Cloud Billing
summary: Learn about TiDB Cloud billing.
---

# TiDB Cloud Billing

TiDB Cloud charges according to the resources that you consume.

## Pricing

### Pricing for TiDB Cloud Dedicated

<CustomContent language="en,zh">

See [TiDB Cloud Dedicated Pricing Details](https://www.pingcap.com/tidb-dedicated-pricing-details/).

</CustomContent>

<CustomContent language="ja">

See [TiDB Cloud Dedicated Pricing Details](https://pingcap.co.jp/tidb-dedicated-pricing-details/).

</CustomContent>

### Pricing for {{{ .starter }}} {#pricing-for-starter}

<CustomContent language="en,zh">

See [{{{ .starter }}} Pricing Details](https://www.pingcap.com/tidb-cloud-starter-pricing-details/).

</CustomContent>

<CustomContent language="ja">

See [{{{ .starter }}} Pricing Details](https://pingcap.co.jp/tidb-cloud-starter-pricing-details/).

</CustomContent>

### Pricing for {{{ .essential }}} {#pricing-for-essential}

For {{{ .essential }}}, you are charged based on the number of provisioned Request Capacity Units (RCUs), **not** on the actual usage by your application. <CustomContent language="en,zh">See [{{{ .essential }}} Pricing Details](https://www.pingcap.com/tidb-cloud-essential-pricing-details/).</CustomContent><CustomContent language="ja">See [{{{ .essential }}} Pricing Details](https://pingcap.co.jp/tidb-cloud-essential-pricing-details/).</CustomContent>

### Pricing for {{{ .premium }}} {#pricing-for-premium}

For {{{ .premium }}}, you are billed based on the actual [Request Capacity Unit (RCU)](/tidb-cloud/tidb-cloud-glossary.md#request-capacity-unit-rcu) consumption and the storage that you actually use, rather than the underlying backend nodes or provisioned disk size. <CustomContent language="en,zh">See [{{{ .premium }}} Pricing Details](https://www.pingcap.com/tidb-cloud-premium-pricing-details/).</CustomContent><CustomContent language="ja">See [{{{ .premium }}} Pricing Details](https://pingcap.co.jp/tidb-cloud-premium-pricing-details/).</CustomContent>

### Pricing for {{{ .byoc }}} {#pricing-for-byoc}

{{{ .byoc}}} costs include infrastructure charges paid directly to your cloud provider, a PingCAP BYOC service fee based on provisioned vCPU capacity, and a separate support fee. BYOC requires the [Enterprise support plan or higher](/tidb-cloud/connected-care-overview.md#connected-care).

For pricing information about {{{ .byoc }}}, <CustomContent language="en,zh">[contact Sales](https://www.pingcap.com/contact-us/).</CustomContent><CustomContent language="ja">[contact Sales](https://pingcap.co.jp/contact-us/).</CustomContent>

### Pricing for {{{ .lake }}} {#pricing-for-lake}

For TiDB Cloud Lake, your costs consist of warehouse, storage, and cloud service fees. <CustomContent language="en,zh">For details, see [TiDB Cloud Lake Pricing & Billing](https://docs.pingcap.com/tidbcloudlake/pricing-billing/).</CustomContent><CustomContent language="ja">For details, see [TiDB Cloud Lake Pricing & Billing](https://docs.pingcap.com/ja/tidbcloudlake/pricing-billing/).</CustomContent>

### Pricing for TiDB Cloud Filesystem

TiDB Cloud Filesystem uses pay-as-you-go pricing for reads, writes, storage, and internet egress, with a monthly free-tier allowance shared across your organization's file systems and regions. For details, see [TiDB Cloud Filesystem Pricing Details](https://www.pingcap.com/tidb-cloud-filesystem-pricing-details/).

## Invoices

If you are in the `Organization Owner` or `Organization Billing Manager` role of your organization, you can manage the invoice information of TiDB Cloud. Otherwise, skip this section.

After you set up the payment method, TiDB Cloud will generate an invoice once your cost reaches a quota, which is $500 by default. If you want to raise the quota or receive one invoice per month, you can <CustomContent language="en,zh">[contact Sales](https://www.pingcap.com/contact-us/).</CustomContent><CustomContent language="ja">[contact Sales](https://pingcap.co.jp/contact-us/).</CustomContent>

<CustomContent language="en,zh">

> **Note:**
>
> If you sign up for TiDB Cloud through [AWS Marketplace](https://aws.amazon.com/marketplace), [Azure Marketplace](https://azuremarketplace.microsoft.com/), [Google Cloud Marketplace](https://console.cloud.google.com/marketplace), or [Alibaba Cloud Marketplace](https://marketplace.alibabacloud.com/), you can pay through your AWS account, Azure account, Google Cloud account, or Alibaba Cloud account directly but cannot add payment methods or download invoices in the TiDB Cloud console.

</CustomContent>

<CustomContent language="ja">

> **Note:**
>
> If you sign up for TiDB Cloud through [AWS Marketplace](https://aws.amazon.com/marketplace), [Azure Marketplace](https://azuremarketplace.microsoft.com/), or [Google Cloud Marketplace](https://console.cloud.google.com/marketplace), you can pay through your AWS account, Azure account, or Google Cloud account directly but cannot add payment methods or download invoices in the TiDB Cloud console.

</CustomContent>

After you contact our sales for receiving an invoice on a monthly basis, TiDB Cloud will generate the invoice for the previous month at the beginning of each month.

Invoice costs include TiDB resource usage consumption, discounts, backup storage costs, support service cost, credit consumption, and data transmission costs in your organization.

For each monthly invoice:

- TiDB Cloud provides the invoice to you on the ninth of each month. From the first to the ninth day, you cannot view the last month's cost details, but can obtain the resource usage information of this month via the billing console.
- The default method for paying invoices is credit card deduction. If you want to use other payment methods, please send a ticket request to let us know.
- You can view the summary and details of charges for the current month and the previous month.

> **Note:**
>
> All billing deductions will be completed through the third-party platform Stripe.

To view the list of invoices, perform the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.

2. In the left navigation pane, click **Billing**.

3. On the **Billing** page, click the **Invoices** tab.

## Billing details

If you are in the `Organization Owner` or `Organization Billing Manager` role of your organization, you can view and export the billing details of TiDB Cloud. Otherwise, skip this section.

After setting the payment method, TiDB Cloud will generate the invoice and billing details of the historical months, and generate the bill details of the current month at the beginning of each month. The billing details include your organization's TiDB resource usage consumption, discounts, backup storage costs, data transmission costs, support service cost, credit consumption, and project splitting information.

> **Note:**
>
> Due to delays and other reasons, the billing details of the current month are for reference only, not guaranteed to be accurate. TiDB Cloud ensures the accuracy of historical bills so that you can perform cost accounting and meet other needs.

To view the billing details, perform the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.

2. In the left navigation pane, click **Billing**.

On the **Billing** page, the **Bills** tab is displayed by default.

The **Bills** tab shows the billing summary by projects & instances and the billing summary by service. You can also see the usage details and download the data in CSV format.

> **Note:**
>
> - Your **Bills** data and the data in **Cost Explorer** or **Usage Details** CSV download are processed and presented at different levels of granularity. **Bills** data is calculated for monthly settlement, while **Cost Explorer** and **Usage Details** CSV download provide more granular breakdowns, such as by day, service, project, cluster, or resource. As a result, the totals might vary slightly due to rounding at different aggregation levels.
> - **Cost Explorer** and **Usage Details** CSV download are intended for usage and cost analysis. If these data sources differ, the amount shown on your invoice is the final amount you owe.

The following are billing explanations related to storage:

- **Row-based storage**: TiDB tables use row-based storage by default, with data stored in **TiKV**. <!--**Use case:** Core online transactional processing (OLTP) workloads that require low-latency reads and writes.-->

- **Columnar storage**: Columnar storage is powered by the **TiFlash** engine. <!--**Use case:** Online analytical processing (OLAP) workloads that benefit from real-time columnar acceleration without requiring additional ETL.-->

- **Dual-layer encryption**: Both row-based storage and columnar storage support dual-layer encryption. This mechanism protects your data with two independent layers of encryption, ensuring that data remains protected even if one layer is compromised.

    - Storage-layer encryption: The underlying cloud provider encrypts all data at rest using its native storage encryption mechanism.
    - Database-layer encryption: On top of the cloud provider's encryption, TiDB Cloud automatically applies a second layer of encryption using either a customer-managed encryption key (CMEK) or an escrow key.

<!--**Use case:** Workloads with strict security and compliance requirements, such as those in the financial services, government, and healthcare industries.-->

## Cost explorer

If you are in the `Organization Owner` or `Organization Billing Manager` role of your organization, you can view and analyze the usage costs of TiDB Cloud. Otherwise, skip this section.

To analyze and customize your cost reports of your organization, perform the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.
2. In the left navigation pane, click **Billing**.
3. On the **Billing** page, click the **Cost Explorer** tab.
4. On the **Cost Explorer** tab, expand the **Filter** section in the upper-right corner to customize your report. You can set the time range, select a grouping option (such as by service, project, cluster, region, product type, and charge type), and apply filters by selecting specific services, projects, clusters, or regions. The cost explorer will display you with the following information:

    - **Cost Graph**: visualizes the cost trends over the selected time range. You can switch between **Monthly**, **Daily**, and **Total** views.
    - **Cost Breakdown**: displays a detailed breakdown of your costs according to the selected grouping option. For further analysis, you can download the data in CSV format.

## Billing profile

Paid organizations can create a billing profile. Information in this profile will be used to determine the tax calculation.

To view or update the billing profile of your organization, perform the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.
2. In the left navigation pane, click **Billing**.
3. On the **Billing** page, click the **Billing Profile** tab.

There are four fields in the billing profile.

### Company name (optional)

If this field is specified, this name will appear on invoices instead of your organization name.

### Billing email (optional)

If this field is specified, invoices and other billing-related notifications will be sent to this email address.

### Primary business address

This is the address of the company that purchases TiDB Cloud services. It is used to calculate any applicable taxes.

### Business tax ID (optional)

If your business is registered for VAT/GST, fill in a valid VAT/GST ID. By providing this information, we will exempt you from charging VAT/GST if applicable. This is important for businesses operating in regions where VAT/GST registration allows for certain tax exemptions or refunds.

## Credits

TiDB Cloud offers a certain number of credits for Proof of Concept (PoC) users. One credit is equivalent to one U.S. dollar. You can use credits to pay TiDB usage fees before the credits become expired.

> **Tip:**
>
> To apply for a PoC, see [Perform a Proof of Concept (PoC) with TiDB Cloud](/tidb-cloud/tidb-cloud-poc.md).

The detailed information of your credits is available on the **Credits** tab, including your total credits, available credits, current usage, and the status.

To view the credit information, perform the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.
2. In the left navigation pane, click **Billing**.
3. On the **Billing** page, click the **Credits** tab.

> **Note:**
>
> - After you set up your payment method, the resource usage fees are first deducted from your unused credits, then from your payment method.
> - Credits cannot be used to pay the support plan fees.

> **Warning:**
>
> During a PoC process:
>
> - If all your credits become expired before you add a payment method, you cannot create a new TiDB Cloud Dedicated cluster. After 3 days, all your existing TiDB Cloud Dedicated clusters will be recycled. After 7 days, all your backups will be recycled. To resume the process, you can add a payment method.
> - If all your credits become expired after you add a payment method, your PoC process goes on, and fees are deducted from your payment method.

## Discounts

If you are in the `Organization Owner` or `Organization Billing Manager` role of your organization, you can view the discount information of TiDB Cloud on the **Discounts** tab. Otherwise, skip this section.

The discount information includes all discounts that you have received, the status, the discount percentage, and the discount start and end date.

To view the discount information, perform the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.
2. In the left navigation pane, click **Billing**.
3. On the **Billing** page, click the **Discounts** tab.

## Payment method

> **Note:**
>
> Each new TiDB Cloud account comes with a free trial. You do not need to subscribe to an AWS Marketplace free trial or link an AWS billing account to access it.

If you are in the `Organization Owner` or `Organization Billing Manager` role of your organization, you can manage the payment information of TiDB Cloud. Otherwise, skip this section.

<CustomContent language="en,zh">

> **Note:**
>
> If you sign up for TiDB Cloud through [AWS Marketplace](https://aws.amazon.com/marketplace), [Azure Marketplace](https://azuremarketplace.microsoft.com/), [Google Cloud Marketplace](https://console.cloud.google.com/marketplace), or [Alibaba Cloud Marketplace](https://marketplace.alibabacloud.com/), you can pay through your AWS account, Azure account, Google Cloud account, or Alibaba Cloud account directly but cannot add payment methods or download invoices in the TiDB Cloud console.

</CustomContent>

<CustomContent language="ja">

> **Note:**
>
> If you sign up for TiDB Cloud through [AWS Marketplace](https://aws.amazon.com/marketplace), [Azure Marketplace](https://azuremarketplace.microsoft.com/), or [Google Cloud Marketplace](https://console.cloud.google.com/marketplace), you can pay through your AWS account, Azure account, or Google Cloud account directly but cannot add payment methods or download invoices in the TiDB Cloud console.

</CustomContent>

The fee is deducted from a bound credit card according to your resource usage. To add a valid credit card, you can use either of the following methods:

- When you are creating a TiDB Cloud Dedicated cluster:

    1. On the **Create Resource** page, click **Add Credit Card**.
    2. In the **Add a Card** dialog, fill in the card information and billing address.
    3. Click **Save Card**.

- Anytime in the billing console:

    1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.
    2. In the left navigation pane, click **Billing**.
    3. On the **Billing** page, click the **Payment Method** tab, and then click **Add a New Card**.
    4. Fill in the credit card information and credit card address, and then click **Save Card**.

        If you do not specify a primary business address in [**Billing profile**](#billing-profile), the credit card address will be used as your primary business address for tax calculation. You can update your primary business address in **Billing profile** anytime.

> **Note:**
>
> To ensure the security of credit card sensitive data, TiDB Cloud does not save any customer credit card information and saves them in the third-party payment platform Stripe. All billing deductions are completed through Stripe.

You can bind multiple credit cards, and set one of them as the default credit card in the payment method of the billing console. After setting, subsequent billings will be automatically deducted from the default credit card.

To set the default credit card, perform the following steps:

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.
2. In the left navigation pane, click **Billing**.
3. On the **Billing** page, click the **Payment Method** tab.
4. Select a credit card in the credit card list, and then click **Yes** when you are prompted to set it as the default credit card.

## Contract

If you are in the `Organization Owner` or `Organization Billing Manager` role of your organization, you can manage your customized TiDB Cloud subscriptions in the TiDB Cloud console to meet compliance requirements. Otherwise, skip this section.

If you have agreed with our sales on a contract and received an email to review and accept the contract online, you can do the following:

1. In the [TiDB Cloud console](https://tidbcloud.com), switch to your target organization using the combo box in the upper-left corner.
2. In the left navigation pane, click **Billing**.
3. On the **Billing** page, click the **Contract** tab.
4. On the **Contract** tab, locate the contract you want to review, and then click **...** in the row of the contract.

<CustomContent language="en,zh">

To learn more about contracts, feel free to [contact our sales](https://www.pingcap.com/contact-us/).

</CustomContent>

<CustomContent language="ja">

To learn more about contracts, feel free to [contact our sales](https://pingcap.co.jp/contact-us/).

</CustomContent>

## Billing from cloud provider marketplace

<CustomContent language="en,zh">

If you are in the `Organization Owner` or `Organization Billing Manager` role of your organization, you can link your TiDB Cloud account to the billing account of your cloud provider (AWS, Azure, Google Cloud, or Alibaba Cloud). Otherwise, skip this section.

</CustomContent>

<CustomContent language="ja">

If you are in the `Organization Owner` or `Organization Billing Manager` role of your organization, you can link your TiDB Cloud account to the billing account of your cloud provider (AWS, Azure, or Google Cloud). Otherwise, skip this section.

</CustomContent>

If you are new to TiDB Cloud and do not have a TiDB Cloud account, you can sign up for a TiDB Cloud account through the marketplace of your cloud provider, and pay for the usage via the billing account of your cloud provider.

<CustomContent language="en,zh">

- To sign up through [AWS Marketplace](https://aws.amazon.com/marketplace), search for `TiDB Cloud` in [AWS Marketplace](https://aws.amazon.com/marketplace), subscribe to TiDB Cloud, and then follow the onscreen instructions to set up your TiDB Cloud account.
- To sign up through [Azure Marketplace](https://azuremarketplace.microsoft.com), search for `TiDB Cloud` in [Azure Marketplace](https://azuremarketplace.microsoft.com), subscribe to TiDB Cloud, and then follow the onscreen instructions to set up your TiDB Cloud account.
- To sign up through [Google Cloud Marketplace](https://console.cloud.google.com/marketplace), search for `TiDB Cloud` in [Google Cloud Marketplace](https://console.cloud.google.com/marketplace), subscribe to TiDB Cloud, and then follow the onscreen instructions to set up your TiDB Cloud account.
- To sign up through [Alibaba Cloud Marketplace](https://marketplace.alibabacloud.com/), search for `TiDB Cloud` in [Alibaba Cloud Marketplace](https://marketplace.alibabacloud.com/), subscribe to TiDB Cloud, and then follow the onscreen instructions to set up your TiDB Cloud account.

If you already have a TiDB Cloud account and you want to pay for the usage via your AWS, Azure, Google Cloud, or Alibaba Cloud billing account, you can link your TiDB Cloud account to your AWS, Azure, Google Cloud, or Alibaba Cloud billing account.

</CustomContent>

<CustomContent language="ja">

- To sign up through [AWS Marketplace](https://aws.amazon.com/marketplace), search for `TiDB Cloud` in [AWS Marketplace](https://aws.amazon.com/marketplace), subscribe to TiDB Cloud, and then follow the onscreen instructions to set up your TiDB Cloud account.
- To sign up through [Azure Marketplace](https://azuremarketplace.microsoft.com), search for `TiDB Cloud` in [Azure Marketplace](https://azuremarketplace.microsoft.com), subscribe to TiDB Cloud, and then follow the onscreen instructions to set up your TiDB Cloud account.
- To sign up through [Google Cloud Marketplace](https://console.cloud.google.com/marketplace), search for `TiDB Cloud` in [Google Cloud Marketplace](https://console.cloud.google.com/marketplace), subscribe to TiDB Cloud, and then follow the onscreen instructions to set up your TiDB Cloud account.

If you already have a TiDB Cloud account and you want to pay for the usage via your AWS, Azure, or Google Cloud billing account, you can link your TiDB Cloud account to your AWS, Azure, or Google Cloud billing account.

</CustomContent>

<SimpleTab>
<div label="AWS Marketplace">

> **Note:**
>
> Subscribing to a free trial through AWS Marketplace requires creating a new TiDB Cloud account; the trial subscription cannot be linked to an existing account. If you already have a TiDB Cloud account and want to pay through AWS, follow the billing account linking steps below.

To link your TiDB Cloud account to an AWS billing account, take the following steps:

1. Open the [AWS Marketplace page](https://aws.amazon.com/marketplace), search for `TiDB Cloud` and select **TiDB Cloud** in the search results. The TiDB Cloud product page is displayed.

2. On the TiDB Cloud product page, click **Continue to Subscribe**. An order page is displayed.

3. On the order page, click **Subscribe**, and then click **Set Up your Account**. You are directed to the TiDB Cloud sign-up page.

4. Check the notification in the upper part of the sign-up page and click **Sign in**.

5. Sign in with your TiDB Cloud account. The **Link to Your AWS Billing Account** page is displayed.

6. On the **Link to Your AWS Billing Account** page, select your target organization and click **Link** to link to your AWS billing account.

    > **Note:**
    >
    > If your organization already has a payment method in TiDB Cloud, the existing payment method for this organization will be replaced by the newly added AWS billing account.

</div>

<div label="Azure Marketplace">

To link your TiDB Cloud account to an Azure billing account, take the following steps:

1. Open the [Azure Marketplace page](https://azuremarketplace.microsoft.com), search for `TiDB Cloud` and select **TiDB Cloud on Azure (PREVIEW)** in the search results. The TiDB Cloud product page is displayed.

2. On the TiDB Cloud product page, click **Get It Now**, accept the terms of use, and then click **Continue** to go to the order page.

    > **Note:**
    >
    > If you have not added your country and region information for your Microsoft account, you also need to enter that information before clicking **Continue**.

3. On the order page, click **Subscribe**, fill in the required information on the **Basics** tab, and then click **Review + subscribe**. If everything looks good, click **Subscribe**, and then wait for a few seconds for the subscription to complete.

4. When the subscription is done, click **Configure account now**. You will be directed to the TiDB Cloud sign-up page.

5. Check the notification in the upper part of the sign-up page and click **Sign in**.

6. Sign in with your TiDB Cloud account. The **Link to Your Azure Billing Account** page is displayed.

7. On the **Link to Your Azure Billing Account** page, select your target organization and click **Link** to link to your Azure billing account.

    > **Note:**
    >
    > If your organization already has a payment method in TiDB Cloud, the existing payment method for this organization will be replaced by the newly added Azure billing account.

</div>

<div label="Google Cloud Marketplace">

To link your TiDB Cloud account to a Google Cloud billing account, take the following steps:

1. Open the [Google Cloud Marketplace page](https://console.cloud.google.com/marketplace), search for `TiDB Cloud` and select **TiDB Cloud** in the search results. The TiDB Cloud product page is displayed.

2. On the TiDB Cloud product page, click **SUBSCRIBE**. A subscription page is displayed.

3. On the subscription page, click **Subscribe**, and then click **Go to product page**. You are directed to the TiDB Cloud sign-up page.

4. Check the notification in the upper part of the sign-up page and click **Sign in**.

5. Sign in with your TiDB Cloud account. The page for linking to your Google Cloud billing account is displayed.

6. On the page, select the target organization and click **Link** to link to your Google Cloud billing account.

    > **Note:**
    >
    > If your organization already has a payment method in TiDB Cloud, the existing payment method for this organization will be replaced by the newly added Google Cloud billing account.

</div>

<CustomContent language="en,zh">

<div label="Alibaba Cloud Marketplace">

To link your TiDB Cloud account to an Alibaba Cloud billing account, take the following steps:

1. Open the [Alibaba Cloud Marketplace page](https://marketplace.alibabacloud.com/), search for `TiDB Cloud` and select **TiDB Cloud** in the search results. The TiDB Cloud product page is displayed.

2. On the TiDB Cloud product page, click **Activate Now**, and then follow the onscreen instructions to confirm the pay-as-you-go mode and view the activation application.

3. On the subscription page, locate your subscription of TiDB Cloud, and then click **Auto Login**. You are directed to the TiDB Cloud sign-up page.

4. Check the notification in the upper part of the sign-up page and click **Sign in**.

5. Sign in with your TiDB Cloud account. The page for linking to your Alibaba Cloud billing account is displayed.

6. On the page, select the target organization and click **Link** to link to your Alibaba Cloud billing account.

    > **Note:**
    >
    > If your organization already has a payment method in TiDB Cloud, the existing payment method for this organization will be replaced by the newly added Alibaba Cloud billing account.

</div>
</CustomContent>
</SimpleTab>
