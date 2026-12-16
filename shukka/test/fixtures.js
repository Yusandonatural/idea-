// テスト用の作りものの注文（実在の人ではない）
let seq = 0;
export function order(over = {}) {
  seq += 1;
  const { shippingAddress, lineItems, ...rest } = over;
  return {
    id: `gid://shopify/Order/${1000 + seq}`,
    name: `#${7000 + seq}`,
    createdAt: '2026-12-15T03:00:00Z',
    note: null,
    customAttributes: [],
    displayFinancialStatus: 'PAID',
    displayFulfillmentStatus: 'UNFULFILLED',
    paymentGatewayNames: ['shopify_payments'],
    shippingLine: { title: '基本送料' },
    shippingAddress: {
      name: '山田花子', company: null, address1: '上深川町1-2-3', address2: 'みどりハイツ101', city: '奈良市',
      province: 'Nara', provinceCode: 'JP-29', zip: '632-0102', countryCodeV2: 'JP', phone: '+81 90-0000-0001', ...shippingAddress,
    },
    billingAddress: { phone: null },
    phone: null,
    lineItems: lineItems || [item('【自然栽培】清一郎煎茶　リーフ 40g', 1, 70)],
    totalPriceSet: { shopMoney: { amount: '1620.0' } },
    totalTaxSet: { shopMoney: { amount: '120.0' } },
    ...rest,
  };
}
export function item(title, quantity = 1, grams = 50, variantTitle = null) {
  return { title, variantTitle, quantity, requiresShipping: true, variant: { inventoryItem: { measurement: { weight: { value: grams, unit: 'GRAMS' } } } } };
}
export const sender = {
  name: '株式会社　悠三堂', zip: '576-0034', address1: '大阪府交野市天野が原町', address2: '２丁目４７番１５号',
  phone: '080-0000-0000', sagawaPhone: '000-0000-0000', sagawaSeal1: '010', b2BillingCode: '', b2BillingBranch: '', b2FareNo: '01',
};
