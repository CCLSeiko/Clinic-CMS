import { Layout, Switch, Dropdown, Space, Avatar } from 'antd'
import {
  SunOutlined,
  MoonOutlined,
  UserOutlined,
  LogoutOutlined,
} from '@ant-design/icons'
import { useTheme } from '../contexts/ThemeContext'

const { Header: AntHeader } = Layout

const Header = () => {
  const { isDark, toggleTheme } = useTheme()

  const items = [
    { key: 'profile', icon: <UserOutlined />, label: '個人設定' },
    { type: 'divider' as const },
    { key: 'logout', icon: <LogoutOutlined />, label: '登出' },
  ]

  return (
    <AntHeader
      className={`flex items-center justify-between px-6 h-16 ${
        isDark ? 'bg-gray-800 text-gray-100' : 'bg-white text-gray-800'
      } shadow-sm`}
    >
      <h1 className={`text-lg font-semibold m-0 ${isDark ? 'text-gray-100' : 'text-gray-800'}`}>
        基層醫療資訊系統
      </h1>
      <Space size="middle">
        <Switch
          checkedChildren={<MoonOutlined />}
          unCheckedChildren={<SunOutlined />}
          checked={isDark}
          onChange={toggleTheme}
        />
        <Dropdown menu={{ items }}>
          <Space className="cursor-pointer">
            <Avatar icon={<UserOutlined />} />
            <span className={isDark ? 'text-gray-100' : 'text-gray-800'}>王大明 醫師</span>
          </Space>
        </Dropdown>
      </Space>
    </AntHeader>
  )
}

export default Header
