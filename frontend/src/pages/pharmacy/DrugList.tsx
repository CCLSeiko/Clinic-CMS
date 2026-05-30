import { Table, Input, Tag, Button } from 'antd'
import { SearchOutlined, PlusOutlined } from '@ant-design/icons'
import { useState } from 'react'

const mockDrugs = [
  { key: '1', code: 'AC001', name: 'Amoxicillin 500mg', category: '抗生素', stock: 500, unit: '粒', price: 5, manufacturer: '永信藥品' },
  { key: '2', code: 'AC002', name: 'Acetaminophen 500mg', category: '解熱鎮痛', stock: 1000, unit: '粒', price: 2, manufacturer: '杏輝藥品' },
  { key: '3', code: 'AC003', name: 'Amlodipine 5mg', category: '心血管', stock: 300, unit: '粒', price: 8, manufacturer: '輝瑞藥品' },
  { key: '4', code: 'AC004', name: 'Loratadine 10mg', category: '抗組織胺', stock: 200, unit: '粒', price: 6, manufacturer: '葛蘭素' },
  { key: '5', code: 'AC005', name: 'Metformin 500mg', category: '降血糖', stock: 50, unit: '粒', price: 4, manufacturer: '諾華' },
]

const DrugList = () => {
  const [search, setSearch] = useState('')
  const filtered = mockDrugs.filter(d =>
    d.name.includes(search) || d.code.includes(search) || d.category.includes(search)
  )

  const columns = [
    { title: '藥品代碼', dataIndex: 'code', key: 'code' },
    { title: '藥品名稱', dataIndex: 'name', key: 'name' },
    { title: '分類', dataIndex: 'category', key: 'category', render: (cat: string) => <Tag>{cat}</Tag> },
    {
      title: '庫存',
      dataIndex: 'stock',
      key: 'stock',
      render: (stock: number) => <span className={stock < 100 ? 'text-red-500 font-bold' : ''}>{stock}</span>,
    },
    { title: '單位', dataIndex: 'unit', key: 'unit', width: 60 },
    { title: '單價', dataIndex: 'price', key: 'price', render: (price: number) => `$${price}` },
    { title: '廠商', dataIndex: 'manufacturer', key: 'manufacturer' },
    { title: '操作', key: 'action', render: () => <a>編輯</a> },
  ]

  return (
    <div>
      <div className="mb-4 flex items-center justify-between">
        <Input
          placeholder="搜尋藥品（名稱/代碼/分類）"
          prefix={<SearchOutlined />}
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="max-w-md"
          allowClear
        />
        <Button type="primary" icon={<PlusOutlined />}>新增藥品</Button>
      </div>
      <Table dataSource={filtered} columns={columns} pagination={{ pageSize: 10 }} />
    </div>
  )
}

export default DrugList
