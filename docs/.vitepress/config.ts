import { defineConfig } from 'vitepress'

export default defineConfig({
  base: '/switchbot-light/',
  title: 'SwitchBot Light',
  description: 'Codex skill for controlling SwitchBot smart lights',
  cleanUrls: true,
  head: [
    ['link', { rel: 'icon', href: '/switchbot-light/logo.svg' }],
    ['meta', { property: 'og:title', content: 'SwitchBot Light' }],
    ['meta', { property: 'og:description', content: 'A Codex skill for controlling SwitchBot smart lights.' }],
    ['meta', { property: 'og:image', content: 'https://sunwood-ai-labs.github.io/switchbot-light/ogp.svg' }]
  ],
  themeConfig: {
    logo: '/logo.svg',
    siteTitle: 'SwitchBot Light',
    socialLinks: [
      { icon: 'github', link: 'https://github.com/Sunwood-ai-labs/switchbot-light' }
    ],
    search: {
      provider: 'local'
    },
    footer: {
      message: 'Released under the MIT License.',
      copyright: 'Copyright © 2026 Sunwood-ai-labs'
    }
  },
  locales: {
    root: {
      label: 'English',
      lang: 'en-US',
      themeConfig: {
        nav: [
          { text: 'Guide', link: '/guide/getting-started' },
          { text: 'Usage', link: '/guide/usage' },
          {
            text: 'Language',
            items: [
              { text: 'English', link: '/' },
              { text: '日本語', link: '/ja/' }
            ]
          },
          { text: 'GitHub', link: 'https://github.com/Sunwood-ai-labs/switchbot-light' }
        ],
        sidebar: {
          '/guide/': [
            {
              text: 'Guide',
              items: [
                { text: 'Getting Started', link: '/guide/getting-started' },
                { text: 'Usage', link: '/guide/usage' },
                { text: 'Skill Design', link: '/guide/skill-design' },
                { text: 'Troubleshooting', link: '/guide/troubleshooting' }
              ]
            }
          ]
        }
      }
    },
    ja: {
      label: '日本語',
      lang: 'ja-JP',
      link: '/ja/',
      themeConfig: {
        nav: [
          { text: 'ガイド', link: '/ja/guide/getting-started' },
          { text: '使い方', link: '/ja/guide/usage' },
          {
            text: '言語',
            items: [
              { text: 'English', link: '/' },
              { text: '日本語', link: '/ja/' }
            ]
          },
          { text: 'GitHub', link: 'https://github.com/Sunwood-ai-labs/switchbot-light' }
        ],
        sidebar: {
          '/ja/guide/': [
            {
              text: 'ガイド',
              items: [
                { text: 'はじめに', link: '/ja/guide/getting-started' },
                { text: '使い方', link: '/ja/guide/usage' },
                { text: 'Skill設計', link: '/ja/guide/skill-design' },
                { text: 'トラブルシュート', link: '/ja/guide/troubleshooting' }
              ]
            }
          ]
        },
        docFooter: {
          prev: '前へ',
          next: '次へ'
        }
      }
    }
  }
})
