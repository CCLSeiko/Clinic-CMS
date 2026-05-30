import { Table, Tag, Input, Select, Space } from 'antd'
import { SearchOutlined } from '@ant-design/icons'
import { useState } from 'react'

const mockBills = [
  { key: '1', no: 'B001', patient: '陳小明', date: '2024-02-15', items: ['掛號費', '藥品費'], total: 350, status: 'paid' },
  { key: '2', no: 'B002', patient: '李小華', date: '2024-02-15', items: ['掛號費', '診察費'], total: 200, status: 'unpaid' },
  { key: '3', no: 'B003', patient: '張大偉', date: '2024-02-14', items: ['掛號費', '藥品費', '檢驗費'], total: 850, status: 'paid' },
  { key: '4', no: 'B004', patient: '王美玲', date: '2024-02-14', items: ['掛號費'], total: 150, status: 'unpaid' },
]

const columns = [
  { title: '單號', dataIndex: 'no', key: 'no' },
  { title: '病患', dataIndex: 'patient', key: 'patient' },
  { title: '日期', dataIndex: 'date', key: 'date' },
  {
    title: '項目',
    dataIndex: 'items',
    key: 'items',
    render: (items: string[]) => items.map(i => <Tag key={i}>{i}</Tag>),
  },
  {
    title: '總金額',
    dataIndex: 'total',
    key: 'total',
    render: (total: number) => <span className="font-bold">${total}</span>,
  },
  {
    title: '狀態',
    dataIndex: 'status',
    key: 'status',
    render: (s: string) => (s === 'paid' ? <Tag color="green">已繳費</Tag> : <Tag color="red">未繳費</Tag>),
  },
  {
    title: '操作',
    key: 'action',
    render: (_: any, record: any) => (record.status === 'unpaid' ? <a>結帳</a> : <a>明細</a>),
  },
]

const BillingDetail = () => {
  const [statusFilter, setStatusFilter] = useState('all')

  const filteredData = mockBills.filter(b =>
    statusFilter === 'all' ? true : b.status === statusFilter
  )

  return (
    <div>
      <div className="mb-4">
        <Space>
          <Input placeholder="搜尋單號/病患" prefix={<SearchOutlined />} className="w-64" allowClear />
          <Select
            value={statusFilter}
            onChange={setStatusFilter}
            style={{ width: 120 }}
            options={[
              { value: 'all', label: '全部' },
              { value: 'paid', label: '已繳費' },
              { value: 'unpaid', label: '未繳費' },
            ]}
          />
        </Space>
      </div>
      <Table dataSource={filteredData} columns={columns} pagination={false} />
    </div>
  )
}

export default BillingDetail
