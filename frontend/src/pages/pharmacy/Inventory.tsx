import { Table, Progress, Tag, Card, Row, Col, Statistic } from 'antd'
import { WarningOutlined } from '@ant-design/icons'

const mockInventory = [
  { key: '1', name: 'Amoxicillin 500mg', current: 500, minStock: 200, maxStock: 1000, unit: '粒', status: 'normal' },
  { key: '2', name: 'Acetaminophen 500mg', current: 1000, minStock: 300, maxStock: 2000, unit: '粒', status: 'normal' },
  { key: '3', name: 'Amlodipine 5mg', current: 50, minStock: 100, maxStock: 500, unit: '粒', status: 'low' },
  { key: '4', name: 'Loratadine 10mg', current: 0, minStock: 100, maxStock: 500, unit: '粒', status: 'out' },
  { key: '5', name: 'Metformin 500mg', current: 150, minStock: 100, maxStock: 500, unit: '粒', status: 'normal' },
]

const columns = [
  { title: '藥品名稱', dataIndex: 'name', key: 'name' },
  { title: '目前庫存', dataIndex: 'current', key: 'current' },
  { title: '單位', dataIndex: 'unit', key: 'unit', width: 60 },
  {
    title: '庫存比例',
    key: 'percentage',
    render: (_: any, r: any) => <Progress percent={Math.round((r.current / r.maxStock) * 100)} size="small" />,
  },
  { title: '安全庫存', dataIndex: 'minStock', key: 'minStock' },
  {
    title: '狀態',
    dataIndex: 'status',
    key: 'status',
    render: (status: string) => {
      if (status === 'low') return <Tag color="orange" icon={<WarningOutlined />}>庫存偏低</Tag>
      if (status === 'out') return <Tag color="red" icon={<WarningOutlined />}>缺貨</Tag>
      return <Tag color="green">正常</Tag>
    },
  },
  { title: '操作', key: 'action', render: () => <a>補貨</a> },
]

const Inventory = () => {
  return (
    <div>
      <Row gutter={16} className="mb-4">
        <Col span={6}>
          <Card size="small"><Statistic title="總藥品數" value={150} /></Card>
        </Col>
        <Col span={6}>
          <Card size="small"><Statistic title="庫存正常" value={120} valueStyle={{ color: '#3f8600' }} /></Card>
        </Col>
        <Col span={6}>
          <Card size="small"><Statistic title="庫存偏低" value={25} valueStyle={{ color: '#faad14' }} /></Card>
        </Col>
        <Col span={6}>
          <Card size="small"><Statistic title="缺貨" value={5} valueStyle={{ color: '#cf1322' }} /></Card>
        </Col>
      </Row>
      <Table dataSource={mockInventory} columns={columns} pagination={false} />
    </div>
  )
}

export default Inventory
