import './App.css';
import {Link, Route, BrowserRouter as Router, Routes} from "react-router-dom";
import {ConfigProvider, Layout, Menu} from "antd";
import Sider from "antd/es/layout/Sider";
import {Content} from "antd/es/layout/layout";
import Config from "./page/Config";
import GoodsModel from "./page/GoodsModel";

function App() {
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
                      <Sider width={148}>
                          <div className="demo-logo-vertical" />
                          <Menu
                              theme="dark"
                              mode="inline"
                              defaultSelectedKeys={['1']}
                          >
                              <Menu.Item key="1" icon={<span className="ant - icon - home" />}>
                                  <Link to="/">检查间隔</Link>
                              </Menu.Item>
                              <Menu.Item key="2" icon={<span className="ant - icon - info - circle" />}>
                                  <Link to="/about">商品模板</Link>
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
