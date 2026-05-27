require("@nomicfoundation/hardhat-toolbox");
require("dotenv").config();
const { TASK_COMPILE_SOLIDITY_GET_SOLC_BUILD } = require("hardhat/builtin-tasks/task-names");

const { PRIVATE_KEY, RPC_URL } = process.env;

// ПУТЬ К ВАШЕМУ КОМПИЛЯТОРУ (проверьте имя файла)
const SOLC_PATH = "C:\\Users\\54321\\AppData\\Local\\hardhat-nodejs\\Cache\\compilers\\windows-amd64\\solc-windows.exe";

// Переопределяем получение компилятора (чтобы не ходить в интернет)
subtask(TASK_COMPILE_SOLIDITY_GET_SOLC_BUILD, async (args, hre, runSuper) => {
  if (args.solcVersion === "0.8.24") {
    return {
      compilerPath: SOLC_PATH,
      isSolcJs: false,
      version: args.solcVersion,
      longVersion: "0.8.24+commit.e11d9f31"
    };
  }
  return runSuper();
});

/** @type import('hardhat/config').HardhatUserConfig */
module.exports = {
  solidity: {
    version: "0.8.24",
    settings: {
      optimizer: {
        enabled: true,
        runs: 200,
      },
    },
  },
  networks: {
    hardhat: {
      chainId: 31337,
    },
    amoy: {
      url: RPC_URL || "",
      accounts: PRIVATE_KEY ? [PRIVATE_KEY] : [],
      chainId: 80002,
      timeout: 120000,
    },
  },
};