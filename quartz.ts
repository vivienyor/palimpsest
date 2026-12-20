import { loadQuartzConfig, loadQuartzLayout } from "./quartz/plugins/loader/config-loader"

const config = await loadQuartzConfig()
const loadedLayout = await loadQuartzLayout()

if (loadedLayout?.head) {
  const originalHead = loadedLayout.head
  loadedLayout.head = (props: any) => {
    const res = originalHead(props)
    if (res && Array.isArray(res.children)) {
      res.children.push({
        type: "meta",
        props: {
          name: "google-site-verification",
          content: "T9Bp74PZgMHcBVr6JeJT_fFRSCcGufefPclNSXk9yjc",
        },
        children: [],
      })
    }
    return res
  }
}

export default config
export const layout = loadedLayout
