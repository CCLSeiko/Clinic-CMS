import { Card, Descriptions, Table, Button, Tag, Space } from 'antd'
import { PrinterOutlined } from '@ant-design/icons'

const billItems = [
  { key: '1', item: '掛號費', quantity: 1, unitPrice: 150, amount: 150 },
  { key: '2', item: '診察費', quantity: 1, unitPrice: 200, amount: 200 },
  { key: '3', item: '藥品費 (Amoxicillin 500mg)', quantity: 21, unitPrice: 5, amount: 105 },
  { key: '4', item: '藥品費 (Acetaminophen 500mg)', quantity: 12, unitPrice: 2, amount: 24 },
]

const columns = [
  { title: '項目', dataIndex: 'item', key: 'item' },
  { title: '數量', dataIndex: 'quantity', key: 'quantity' },
  { title: '單價', dataIndex: 'unitPrice', key: 'unitPrice', render: (p: number) => `$${p}` },
  { title: '金額', dataIndex: 'amount', key: 'amount', render: (a: number) => <span className="font-bold">${a}</span> },
]

const total = billItems.reduce((sum, i) => sum + i.amount, 0)

const Checkout = () => {
  return (
    <div className="max-w-2xl mx-auto">
      <Card title="收費明細" extra={<Tag color="red">未繳費</Tag>}>
        <Descriptions column={2} size="small">
          <Descriptions.Item label="病患姓名">陳小明</Descriptions.Item>
          <Descriptions.Item label="病歷號">P00001</Descriptions.Item>
          <Descriptions.Item label="就診日期">2024-02-15</Descriptions.Item>
          <Descriptions.Item label="醫師">王大明</Descriptions.Item>
        </Descriptions>
        <Table dataSource={billItems} columns={columns} pagination={false} className="mt-4" />
        <div className="flex justify-between items-center mt-4">
          <span className="text-xl font-bold">
            總計：<span className="text-red-500">${total}</span>
          </span>
          <Space>
            <Button icon={<PrinterOutlined />}>列印收據</Button>
            <Button type="primary" size="large">確認結帳</Button>
          </Space>
        </div>
      </Card>
    </div>
  )
}

export default Checkout
