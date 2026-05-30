import { Card, Col, Row, Statistic } from 'antd'
import { UserOutlined, MedicineBoxOutlined, ShoppingCartOutlined, DollarOutlined } from '@ant-design/icons'

const Dashboard = () => {
  return (
    <div>
      <h2 className="text-2xl font-bold mb-6">儀表板</h2>
      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic title="今日掛號" value={42} prefix={<UserOutlined />} suffix="人" />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic title="待看診" value={15} prefix={<MedicineBoxOutlined />} suffix="人" />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic title="待調劑" value={23} prefix={<ShoppingCartOutlined />} suffix="件" />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card>
            <Statistic title="今日收入" value={52800} prefix={<DollarOutlined />} suffix="元" />
          </Card>
        </Col>
      </Row>
      <Row gutter={[16, 16]} className="mt-4">
        <Col xs={24} lg={12}>
          <Card title="今日門診狀態" />
        </Col>
        <Col xs={24} lg={12}>
          <Card title="近期預約" />
        </Col>
      </Row>
    </div>
  )
}

export default Dashboard
