import logo from './logo.svg';
import './App.css';
import {Link, Route, BrowserRouter as Router, Routes} from "react-router-dom";
import {Button, ConfigProvider, Flex, Layout, Menu, theme} from "antd";
import {useState} from "react";
import Sider from "antd/es/layout/Sider";
import {Content} from "antd/es/layout/layout";
import Config from "./page/Config";
import GoodsModel from "./page/GoodsModel";

const {Header} = Layout;

function App() {
    const [collapsed, setCollapsed] = useState(false);
    // const {
    //     token: { colorBgContainer, borderRadiusLG },
    // } = theme.useToken();
    return (
          <ConfigProvider
            theme={{
              components: {
                Layout: {
                    headerBg: '#ffffff',
                    headerPadding:'0'
                },
              },
            }}
          >
              <Router>
                  <Layout style={{ height: '100vh' }}>
                      <Sider trigger={null} collapsible collapsed={collapsed} >
                          <div className="demo-logo-vertical" />
                          <Menu
                              theme="dark"
                              mode="inline"
                              defaultSelectedKeys={['1']}
                          >
                              <Menu.Item key="1" icon={<span className="ant - icon - home" />}>
                                  <Link to="/">配置信息</Link>
                              </Menu.Item>
                              <Menu.Item key="2" icon={<span className="ant - icon - info - circle" />}>
                                  <Link to="/about">商品模版</Link>
                              </Menu.Item>
                          </Menu>
                      </Sider>
                      <Layout >

                          <Content
                              style={{
                                  // margin: '24px 16px',
                                  padding: 10,
                                  minHeight: 280,


                              }}
                          >
                              <Routes>
                                  <Route path="/" element={<Config />} />
                                  <Route path="/about" element={<GoodsModel />} />
                              </Routes>
                          </Content>

                      </Layout>
                  </Layout>
              </Router>


          </ConfigProvider>




  );
}

export default App;
