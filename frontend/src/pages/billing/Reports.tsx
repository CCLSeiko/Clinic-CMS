import { Card, Row, Col, Statistic, Table, DatePicker, Select } from 'antd'

const dailyData = [
  { key: '1', date: '2024-02-15', visits: 42, revenue: 52800, drugs: 32000, exams: 8800, others: 12000 },
  { key: '2', date: '2024-02-14', visits: 38, revenue: 45600, drugs: 28000, exams: 7600, others: 10000 },
  { key: '3', date: '2024-02-13', visits: 45, revenue: 54200, drugs: 33000, exams: 9200, others: 12000 },
  { key: '4', date: '2024-02-12', visits: 40, revenue: 48800, drugs: 29000, exams: 8800, others: 11000 },
]

const columns = [
  { title: '日期', dataIndex: 'date', key: 'date' },
  { title: '就診人數', dataIndex: 'visits', key: 'visits' },
  {
    title: '總收入',
    dataIndex: 'revenue',
    key: 'revenue',
    render: (v: number) => `$${v.toLocaleString()}`,
  },
  {
    title: '藥品收入',
    dataIndex: 'drugs',
    key: 'drugs',
    render: (v: number) => `$${v.toLocaleString()}`,
  },
  {
    title: '檢驗收入',
    dataIndex: 'exams',
    key: 'exams',
    render: (v: number) => `$${v.toLocaleString()}`,
  },
  {
    title: '其他收入',
    dataIndex: 'others',
    key: 'others',
    render: (v: number) => `$${v.toLocaleString()}`,
  },
]

const Reports = () => {
  const totalRevenue = dailyData.reduce((s, r) => s + r.revenue, 0)
  const totalVisits = dailyData.reduce((s, r) => s + r.visits, 0)

  return (
    <div>
      <div className="mb-4 flex gap-3">
        <DatePicker picker="month" placeholder="選擇月份" />
        <Select
          defaultValue="daily"
          style={{ width: 120 }}
          options={[
            { value: 'daily', label: '日報表' },
            { value: 'monthly', label: '月報表' },
          ]}
        />
        <Select
          defaultValue="all"
          style={{ width: 120 }}
          options={[
            { value: 'all', label: '全部' },
            { value: 'clinic', label: '門診' },
            { value: 'pharmacy', label: '藥局' },
          ]}
        />
      </div>
      <Row gutter={16} className="mb-4">
        <Col span={8}>
          <Card><Statistic title="總收入" value={totalRevenue} prefix="$" /></Card>
        </Col>
        <Col span={8}>
          <Card><Statistic title="總就診人次" value={totalVisits} suffix="人" /></Card>
        </Col>
        <Col span={8}>
          <Card>
            <Statistic
              title="平均每人收費"
              value={Math.round(totalRevenue / totalVisits)}
              prefix="$"
              suffix="元"
            />
          </Card>
        </Col>
      </Row>
      <Table dataSource={dailyData} columns={columns} pagination={false} />
    </div>
  )
}

export default Reports
