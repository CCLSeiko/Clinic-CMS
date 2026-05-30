import { useState } from 'react'
import { Card, Form, Input, Select, Button, Row, Col } from 'antd'

const { TextArea } = Input

const SOAPForm = () => {
  const [form] = Form.useForm()
  const [selectedPatient, setSelectedPatient] = useState('陳小明')

  const handleSubmit = (values: any) => {
    console.log(values)
  }

  return (
    <div>
      <div className="mb-4">
        <span className="font-medium mr-2">目前病患：</span>
        <Select
          value={selectedPatient}
          onChange={setSelectedPatient}
          style={{ width: 250 }}
          options={[
            { value: '陳小明', label: '陳小明 (P00001)' },
            { value: '李小華', label: '李小華 (P00002)' },
          ]}
        />
      </div>
      <Form form={form} layout="vertical" onFinish={handleSubmit}>
        <Row gutter={16}>
          <Col span={12}>
            <Card title="S - 主觀資料 (Subjective)" className="h-full">
              <Form.Item label="主訴 (Chief Complaint)" name="chiefComplaint">
                <TextArea rows={3} placeholder="病患主訴症狀..." />
              </Form.Item>
              <Form.Item label="現病史 (HPI)" name="hpi">
                <TextArea rows={3} placeholder="現病史描述..." />
              </Form.Item>
            </Card>
          </Col>
          <Col span={12}>
            <Card title="O - 客觀資料 (Objective)" className="h-full">
              <Form.Item label="生命徵象" name="vitals">
                <Input placeholder="例如：BP 120/80, HR 72, BT 36.5°C" />
              </Form.Item>
              <Form.Item label="身體檢查發現" name="exam">
                <TextArea rows={3} placeholder="檢查結果..." />
              </Form.Item>
            </Card>
          </Col>
        </Row>
        <Row gutter={16} className="mt-4">
          <Col span={12}>
            <Card title="A - 評估 (Assessment)">
              <Form.Item label="診斷" name="diagnosis">
                <Select mode="tags" placeholder="輸入診斷" />
              </Form.Item>
            </Card>
          </Col>
          <Col span={12}>
            <Card title="P - 計畫 (Plan)">
              <Form.Item label="治療計畫" name="plan">
                <TextArea rows={3} placeholder="治療計畫..." />
              </Form.Item>
              <Form.Item label="備註" name="note">
                <TextArea rows={2} />
              </Form.Item>
            </Card>
          </Col>
        </Row>
        <Form.Item className="mt-4">
          <Button type="primary" htmlType="submit" size="large">儲存病歷</Button>
        </Form.Item>
      </Form>
    </div>
  )
}

export default SOAPForm
