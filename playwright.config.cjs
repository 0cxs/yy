const {defineConfig} = require('@playwright/test');
module.exports=defineConfig({
  testDir:'tests/browser',workers:1,timeout:20000,
  use:{baseURL:'http://127.0.0.1:8091',channel:'msedge',headless:true,screenshot:'only-on-failure'},
  webServer:{command:'python tooling/preview_server.py',url:'http://127.0.0.1:8091',reuseExistingServer:false,timeout:20000},
  reporter:[['list'],['html',{open:'never'}]]
});
