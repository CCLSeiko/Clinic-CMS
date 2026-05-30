import { Table, Input } from 'antd'
import { SearchOutlined } from '@ant-design/icons'
import { useState } from 'react'

const mockData = [
  { key: '1', chartNo: 'P00001', name: '陳小明', gender: '男', age: 35, phone: '0912-345-678', lastVisit: '2024-01-15' },
  { key: '2', chartNo: 'P00002', name: '李小華', gender: '女', age: 28, phone: '0923-456-789', lastVisit: '2024-01-20' },
  { key: '3', chartNo: 'P00003', name: '張大偉', gender: '男', age: 45, phone: '0934-567-890', lastVisit: '2024-02-01' },
  { key: '4', chartNo: 'P00004', name: '王美玲', gender: '女', age: 52, phone: '0945-678-901', lastVisit: '2024-02-10' },
]

const columns = [
  { title: '病歷號', dataIndex: 'chartNo', key: 'chartNo' },
  { title: '姓名', dataIndex: 'name', key: 'name' },
  { title: '性別', dataIndex: 'gender', key: 'gender', width: 60 },
  { title: '年齡', dataIndex: 'age', key: 'age', width: 60 },
  { title: '電話', dataIndex: 'phone', key: 'phone' },
  { title: '最後就診', dataIndex: 'lastVisit', key: 'lastVisit' },
  {
    title: '操作',
    key: 'action',
    render: () => <a>掛號</a>,
  },
]

const PatientList = () => {
  const [search, setSearch] = useState('')

  const filteredData = mockData.filter(p =>
    p.name.includes(search) || p.chartNo.includes(search) || p.phone.includes(search)
  )

  return (
    <div>
      <div className="mb-4">
        <Input
          placeholder="搜尋病患（姓名/病歷號/電話）"
          prefix={<SearchOutlined />}
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="max-w-md"
          allowClear
        />
      </div>
      <Table dataSource={filteredData} columns={columns} pagination={{ pageSize: 10 }} />
    </div>
  )
}

export default PatientList
