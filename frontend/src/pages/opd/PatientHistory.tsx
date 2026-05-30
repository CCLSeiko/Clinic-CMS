import { Table, Tag, Card } from 'antd'

const historyColumns = [
  { title: '就診日期', dataIndex: 'date', key: 'date' },
  { title: '診斷', dataIndex: 'diagnosis', key: 'diagnosis' },
  { title: '主治醫師', dataIndex: 'doctor', key: 'doctor' },
  {
    title: '處方',
    dataIndex: 'prescription',
    key: 'prescription',
    render: (drugs: string[]) => drugs.map(d => <Tag key={d}>{d}</Tag>),
  },
]

const historyData = [
  { key: '1', date: '2024-01-15', diagnosis: '急性上呼吸道感染', doctor: '王大明', prescription: ['Amoxicillin', 'Acetaminophen'] },
  { key: '2', date: '2023-12-20', diagnosis: '高血壓', doctor: '王大明', prescription: ['Amlodipine'] },
  { key: '3', date: '2023-11-05', diagnosis: '過敏性鼻炎', doctor: '李明', prescription: ['Loratadine'] },
]

const PatientHistory = () => {
  return (
    <Card title="陳小明 的就診紀錄">
      <Table dataSource={historyData} columns={historyColumns} pagination={false} />
    </Card>
  )
}

export default PatientHistory
