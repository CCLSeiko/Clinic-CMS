import { useState } from 'react'
import { Table, Button, Select, Space, Card } from 'antd'
import { PlusOutlined, DeleteOutlined } from '@ant-design/icons'

interface DrugRow {
  key: string
  drugName: string
  dosage: string
  frequency: string
  days: number
  quantity: number
}

const Prescription = () => {
  const [drugs, setDrugs] = useState<DrugRow[]>([
    { key: '1', drugName: 'Amoxicillin 500mg', dosage: '1粒', frequency: 'tid', days: 7, quantity: 21 },
    { key: '2', drugName: 'Acetaminophen 500mg', dosage: '1粒', frequency: 'qid', days: 3, quantity: 12 },
  ])

  const columns = [
    { title: '藥品', dataIndex: 'drugName', key: 'drugName' },
    { title: '劑量', dataIndex: 'dosage', key: 'dosage' },
    { title: '頻率', dataIndex: 'frequency', key: 'frequency' },
    { title: '天數', dataIndex: 'days', key: 'days' },
    { title: '數量', dataIndex: 'quantity', key: 'quantity' },
    {
      title: '操作',
      key: 'action',
      render: () => <Button danger icon={<DeleteOutlined />} size="small">刪除</Button>,
    },
  ]

  return (
    <Card title="處方箋">
      <Table dataSource={drugs} columns={columns} pagination={false} className="mb-4" />
      <Space>
        <Select placeholder="選擇藥品" style={{ width: 250 }} />
        <Button type="dashed" icon={<PlusOutlined />}>新增藥品</Button>
      </Space>
      <div className="mt-4 flex justify-end gap-3">
        <Button>列印處方</Button>
        <Button type="primary">送出調劑</Button>
      </div>
    </Card>
  )
}

export default Prescription
