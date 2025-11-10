import type { FunctionComponent, SVGAttributes } from 'react'

declare module '*.module.css' {
  const classes: Record<string, string>
  export default classes
}

declare module '*.module.scss' {
  const classes: Record<string, string>
  export default classes
}

declare module '*.module.sass' {
  const classes: Record<string, string>
  export default classes
}

declare module '*.svg' {
  const content: FunctionComponent<SVGAttributes<SVGElement>>
  export default content
}


