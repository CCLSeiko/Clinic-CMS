import { Form, Input, DatePicker, Button, Card, Row, Col, Radio, message } from 'antd'
import dayjs from 'dayjs'
import { createPatient } from '@/api'
import { useState } from 'react'

const AddPatient = () => {
  const [form] = Form.useForm()
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (values: any) => {
    setLoading(true)
    try {
      const payload = {
        name: values.name,
        id_card: values.id_card,
        gender: values.gender === 'male' ? 'M' : 'F',
        birth_date: values.birth_date?.format('YYYY-MM-DD'),
        phone: values.phone,
        mobile: values.mobile,
        email: values.email,
        address: values.address,
        emergency_contact: values.emergency_contact,
        emergency_phone: values.emergency_phone,
        allergy_info: values.allergy_info,
      }
      const res = await createPatient(payload)
      message.success(`病患建立成功！病歷號: ${res.data.chart_no}`)
      form.resetFields()
    } catch (err: any) {
      const msg = err?.response?.data?.detail || '建立失敗'
      message.error(msg)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Card title="新增病患">
      <Form form={form} layout="vertical" onFinish={handleSubmit} className="max-w-2xl">
        <Row gutter={16}>
          <Col span={12}>
            <Form.Item label="姓名" name="name" rules={[{ required: true, message: '請輸入姓名' }]}>
              <Input placeholder="王小明" />
            </Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item label="身分證字號" name="id_card" rules={[{ required: true, message: '請輸入身分證字號' }]}>
              <Input placeholder="A123456789" />
            </Form.Item>
          </Col>
        </Row>
        <Row gutter={16}>
          <Col span={8}>
            <Form.Item label="性別" name="gender" rules={[{ required: true, message: '請選擇性別' }]}>
              <Radio.Group>
                <Radio value="male">男</Radio>
                <Radio value="female">女</Radio>
              </Radio.Group>
            </Form.Item>
          </Col>
          <Col span={8}>
            <Form.Item label="生日" name="birth_date" rules={[{ required: true, message: '請選擇生日' }]}>
              <DatePicker className="w-full" />
            </Form.Item>
          </Col>
          <Col span={8}>
            <Form.Item label="電話" name="phone">
              <Input placeholder="02-12345678" />
            </Form.Item>
          </Col>
        </Row>
        <Row gutter={16}>
          <Col span={12}>
            <Form.Item label="手機" name="mobile">
              <Input placeholder="0912345678" />
            </Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item label="Email" name="email">
              <Input placeholder="example@email.com" />
            </Form.Item>
          </Col>
        </Row>
        <Form.Item label="地址" name="address">
          <Input.TextArea rows={2} placeholder="台北市中正區..." />
        </Form.Item>
        <Row gutter={16}>
          <Col span={12}>
            <Form.Item label="緊急聯絡人" name="emergency_contact">
              <Input placeholder="王大明" />
            </Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item label="緊急聯絡電話" name="emergency_phone">
              <Input placeholder="0912345678" />
            </Form.Item>
          </Col>
        </Row>
        <Form.Item label="過敏史" name="allergy_info">
          <Input.TextArea rows={2} placeholder="青霉素過敏..." />
        </Form.Item>
        <Form.Item>
          <Button type="primary" htmlType="submit" loading={loading} size="large">
            儲存病患資料
          </Button>
        </Form.Item>
      </Form>
    </Card>
  )
}

export default AddPatient
